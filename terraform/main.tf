terraform {
  required_version = ">= 1.0"

  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

provider "local" {}

resource "local_file" "deployment_info" {
  filename = "${path.module}/provisioned_resource.txt"

  content = <<-EOT
    Task Manager infrastructure provisioned using Terraform.
    Application: Task Manager
    Environment: Development
  EOT
}
