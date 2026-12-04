# Cloudflare

This directory is the record of the Cloudflare resources that Extra Life owns. Change them here, not in the dashboard.

| Resource | Tool | Where |
| --- | --- | --- |
| `extralife-ota` R2 bucket | OpenTofu | [`tofu/r2.tf`](tofu/r2.tf) |
| `extralife-ota.wimpys.world` custom domain on `extralife-ota` | Wrangler | See [What OpenTofu does not manage](#what-opentofu-does-not-manage) |
| OTA artefacts and `releases.json` in `extralife-ota` | rclone | `just publish-ota` |

## Everyday use

Run the recipes from the repository root, inside the development shell:

```sh
just cloudflare-plan
just cloudflare-apply
```

`cloudflare-apply` shows the plan and asks for confirmation before it changes anything.

The recipes read `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` from `~/.config/sops-nix/secrets/`, which Home Manager renders from `wimpysworld/nix-config`. They derive the S3 credentials for the `wimpysworld-tofu-state` state bucket from the token: the access key is the token ID, and the secret is the SHA-256 of the token value. The state key is `extra-life/terraform.tfstate`.

## What OpenTofu does not manage

| Resource | Reason | Recreate with |
| --- | --- | --- |
| `extralife-ota.wimpys.world` custom domain on `extralife-ota` | The provider cannot import R2 custom domains | `wrangler r2 bucket domain add extralife-ota --domain extralife-ota.wimpys.world --zone-id 0d4eb01a999804fb05ea15daf74d3387` |

The bucket keeps the default lifecycle rule, which aborts incomplete multipart uploads after seven days, so OpenTofu does not manage a lifecycle rule.

## Other Cloudflare resources

DNS, zone settings, and Email Routing for `wimpys.world` live in `wimpysworld/nix-config` under `cloudflare/`.
