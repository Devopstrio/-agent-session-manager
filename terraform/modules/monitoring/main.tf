resource "aws_cloudwatch_metric_alarm" "session_lock_contention_alarm" {
  alarm_name          = "agent-session-lock-contention-warning"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "SessionLockContentionCount"
  namespace           = "Devopstrio/AgentSessionManager"
  period              = 300
  statistic           = "Sum"
  threshold           = 10
  alarm_description   = "Alarm when agent session concurrency lock contention exceeds 10 per 5 minutes"
}
