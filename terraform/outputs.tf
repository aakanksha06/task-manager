output "provisioned_file_path" {
  description = "Path of the file created by Terraform"
  value       = local_file.deployment_info.filename
}

output "provisioned_message" {
  description = "Content written to the provisioned file"
  value       = local_file.deployment_info.content
}
