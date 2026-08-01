terraform {
  required_version = ">= 1.6.0"
}

resource "aws_vpc" "agent_session_manager_vpc" {
  cidr_block           = var.vpc_cidr
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name        = "agent-session-manager-vpc"
    Environment = var.environment
    ManagedBy   = "Devopstrio"
  }
}
