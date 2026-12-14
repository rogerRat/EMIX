"""PI0 with dual-branch EMIX flow matching."""

from lerobot.policies.pi0.modeling_pi0 import PI0Policy
from lerobot.utils.constants import ACTION, OBS_LANGUAGE_ATTENTION_MASK, OBS_LANGUAGE_TOKENS

from .cfg_emix_pi0 import EmixPI0Config


class EmixPI0Policy(PI0Policy):
    config_class = EmixPI0Config
    name = "emix_pi0"

    def forward(self, batch, reduction="mean"):
        if "emix_actions" not in batch:
            return super().forward(batch, reduction=reduction)

        images, image_masks = self._preprocess_images(batch)
        tokens = batch[OBS_LANGUAGE_TOKENS]
        token_masks = batch[OBS_LANGUAGE_ATTENTION_MASK]
        state = self.prepare_state(batch)
        action_a, action_b = [
            self.prepare_action({ACTION: action}) for action in batch["emix_actions"]
        ]
        noise = self.model.sample_noise(action_a.shape, action_a.device)
        time = self.model.sample_time(action_a.shape[0], action_a.device)
        loss_a = self.model.forward(images, image_masks, tokens, token_masks, state, action_a, noise, time)
        loss_b = self.model.forward(images, image_masks, tokens, token_masks, state, action_b, noise, time)
        if self.config.mixup_image_mode == "patch":
            losses = loss_a + loss_b
        else:
            alpha = batch["emix_alpha"].to(loss_a).reshape(-1, 1, 1)
            losses = alpha * loss_a + (1.0 - alpha) * loss_b
        if "action_is_pad" in batch:
            losses = losses.masked_fill(batch["action_is_pad"].unsqueeze(-1), 0)
        action_dim = self.config.output_features[ACTION].shape[0]
        losses = losses[:, :, :action_dim] * self.config.mixup_loss_weight
        per_sample = losses.mean(dim=(1, 2))
        return (per_sample if reduction == "none" else per_sample.mean()), {
            "loss": per_sample.mean().item(),
            "emix_loss_weight": self.config.mixup_loss_weight,
        }
