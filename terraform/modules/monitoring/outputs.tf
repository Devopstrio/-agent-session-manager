output "alarm_arn" {
  value       = aws_cloudwatch_metric_alarm.session_lock_contention_alarm.arn
  description = "CloudWatch Alarm ARN"
}
