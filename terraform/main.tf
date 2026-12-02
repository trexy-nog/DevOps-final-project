terraform {
  required_version = ">= 1.4.0"
}

resource "terraform_data" "devops_project" {
  input = {
    project     = "DevOps System Health Check"
    version     = "1.0"
    environment = "local"
  }
}

output "project_name" {
  value = terraform_data.devops_project.output.project
}

output "environment" {
  value = terraform_data.devops_project.output.environment
}