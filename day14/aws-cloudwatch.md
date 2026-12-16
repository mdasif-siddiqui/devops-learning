1. What is Amazon CloudWatch?
   CloudWatch is AWS’s monitoring service. It collects metrics and logs from AWS resources and applications, lets you visualize them in dashboards, and can trigger alerts when something needs attention. Amazon CloudWatch
2. What is the difference between metrics and logs?
   A metric is a numeric measurement tracked over time, like average CPU usage or the number of HTTP 500 responses per minute. A log records details about an individual event, such as a failed Rails request with its timestamp, request ID, and exception. Metrics show when and how often a problem happens. Logs help explain why. Amazon CloudWatch
3. What is a CloudWatch alarm?
   A CloudWatch alarm evaluates a condition over a defined period. For example, I could configure an alarm to enter the ALARM state when average EC2 CPU usage stays above 80% for three consecutive five-minute periods. A state change can trigger an action, such as publishing a message to SNS. Amazon CloudWatch
4. What is an SNS notification?
   Amazon Simple Notification Service (SNS) delivers messages to subscribers. For example, CloudWatch can publish an alarm message to an SNS topic, and SNS can send an email to everyone subscribed to that topic. Amazon Simple Notification Service
5. How can you monitor EC2 memory utilization?
   On a Linux EC2 instance, I’d install the CloudWatch agent, give it permission to publish metrics through the instance’s IAM role, and configure it to collect mem_used_percent. Standard EC2 metrics cover measurements such as CPU, while the agent collects memory usage from inside the operating system. Amazon CloudWatch
6. Which metrics are important for PostgreSQL?
   On RDS, I’d watch CPU utilization, freeable memory, database connections, free storage, and read/write latency. If there are read replicas, I’d also monitor replica lag. Within PostgreSQL, I’d check for slow queries and lock waits to understand what’s driving the database load. docs.aws.amazon.com
7. How would you investigate a slow website?
   I’d first identify when the slowdown started and whether it affects one route or the whole site. Then I’d compare request latency, traffic, and error rates around that time. For a slow Rails request, I’d follow its request ID through the logs and check where the time went. For example, if the request spent most of its time in PostgreSQL, I’d inspect the slow queries and check for locks or storage latency.
8. What does INSUFFICIENT_DATA mean?
   CloudWatch doesn’t have enough usable data to decide whether the alarm should be OK or ALARM. This can happen when an alarm is new, the metric has stopped reporting, or its namespace or dimensions are configured incorrectly. I’d check whether the expected data points are arriving and review the alarm’s missing-data setting. Amazon CloudWatch
9. How can you identify application failures?
   I’d look for a rise in HTTP 5xx responses, failed health checks, or failed background jobs. Then I’d search the application logs around the first failure and use request IDs or stack traces to find recurring errors. I’d also check whether a deployment or configuration change happened just before the failures began.
10. What would you monitor in a production Rails application?
    I’d start with what users experience: availability, request volume, p95 response time, and 5xx error rate. To diagnose problems, I’d also track EC2 CPU and memory, PostgreSQL connections and slow queries, and background job failures and queue wait time. For WeSIS, I’d monitor CSV export duration and failures too, since an export can fail even while the rest of the site looks healthy.
