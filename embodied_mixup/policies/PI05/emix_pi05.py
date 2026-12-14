"""PI0.5 with dual-branch EMIX flow matching."""

from lerobot.policies.pi05.modeling_pi05 import PI05Policy
from lerobot.utils.constants import ACTION, OBS_LANGUAGE_ATTENTION_MASK, OBS_LANGUAGE_TOKENS

from .cfg_emix_pi05 import EmixPI05Config


class EmixPI05Policy(PI05Policy):
    config_class = EmixPI05Config
    name = "emix_pi05"

    def forward(self, batch, reduction="mean"):
        if "emix_actions" not in batch:
            return super().forward(batch, reduction=reduction)

        images, image_masks = self._preprocess_images(batch)
        tokens = batch[OBS_LANGUAGE_TOKENS]
        token_masks = batch[OBS_LANGUAGE_ATTENTION_MASK]
        action_a, action_b = [
            self.prepare_action({ACTION: action}) for action in batch["emix_actions"]
        ]
        noise = self.model.sample_noise(action_a.shape, action_a.device)
        time = self.model.sample_time(action_a.shape[0], action_a.device)
        loss_a = self.model.forward(images, image_masks, tokens, token_masks, action_a, noise, time)
        loss_b = self.model.forward(images, image_masks, tokens, token_masks, action_b, noise, time)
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
