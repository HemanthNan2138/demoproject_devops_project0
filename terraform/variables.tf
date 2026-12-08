variable "aws_region" {
  description = "AWS Region"
  type        = string
  default     = "eu-central-1"
}

variable "project_name" {
  description = "Project Name"
  type        = string
  default     = "demoproject"
}

variable "environment" {
  description = "Environment"
  type        = string
  default     = "Lab"
}

variable "instance_types" {
  description = "Instance types for control plane, workers and Jenkins"
  type        = list(string)

  validation {
    condition     = length(var.instance_types) == 4
    error_message = "Exactly four instance types must be provided."
  }
}

variable "key_name" {
  description = "AWS Key Pair"
  type        = string
}

variable "root_volume_size" {
  description = "Root Volume Size in GB"
  type        = number
  default     = 30
}

variable "allowed_ssh_ip" {
  description = "Your laptop public IP in CIDR notation"
  type        = string
}
