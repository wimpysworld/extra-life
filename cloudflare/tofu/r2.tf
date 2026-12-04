# The OTA bucket that `just publish-ota` uploads to. The provider cannot
# import R2 custom domains, so cloudflare/README.md records
# extralife-ota.wimpys.world instead.
resource "cloudflare_r2_bucket" "ota" {
  account_id = var.account_id
  name       = "extralife-ota"
}
