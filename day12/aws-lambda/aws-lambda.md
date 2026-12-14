# 1. What is serverless computing?
   Serverless computing is a way to run applications where the cloud provider manages the servers and handles scaling. You deploy your code and configure the resources it needs. With on-demand AWS Lambda, for example, you typically pay based on requests and execution time. Amazon Web Services
# 2. What is AWS Lambda?
   AWS Lambda is a service that runs your code as a function when something invokes it. For example, uploading a file to Amazon S3 can trigger a Lambda function that validates the file. Each run of the function is called an invocation. Amazon Web Services
# 3. What is an event-driven architecture?
   It’s a design where parts of an application react to events that describe something that happened. For example, Rails can put an “export requested” message on a queue, and a separate worker can process it while Rails continues serving the user. AWS Lambda
# 4. What is the difference between EC2 and Lambda?
   EC2 gives you a virtual machine. You choose its size and operating system, install software, and manage the services running on it. Lambda runs individual functions. AWS manages the underlying execution environment and on-demand scaling, and each standard invocation has a maximum runtime of 15 minutes. Amazon Elastic Compute Cloud
# 5. Why does Lambda need an IAM execution role?
   The execution role gives the function permission to do things in AWS while it runs. For example, an export function might need permission to read messages from one SQS queue, write files to a specific S3 location, and send logs to CloudWatch. Give it only the permissions it needs for that job. AWS Lambda
# 6. What happens when Lambda exceeds its timeout?
   Lambda stops the function and marks the invocation as failed. Any work it already completed, such as writing a file to S3, can still be there. Retry behavior depends on how the function was invoked. For asynchronous invocations managed by Lambda, a timeout triggers up to two retries by default. AWS Lambda
# 7. What is a cold start?
   A cold start happens when Lambda needs to create a fresh execution environment and initialize your code before it can handle the event. That setup adds latency. A later invocation can be faster if Lambda reuses the initialized environment. AWS Lambda
# 8. How can you investigate a failed Lambda invocation?
   Start with the function’s CloudWatch Logs. Find the invocation by request ID or timestamp, then look for an exception, an AccessDenied error, or a timeout. Check the Errors, Duration, and Throttles metrics to see whether the problem is recurring. If the logs are missing, verify that the execution role can write to CloudWatch Logs. AWS Lambda
# 9. When would you prefer EC2?
   I’d choose EC2 for a workload that needs an always-running process, control over the operating system, or jobs that routinely take longer than Lambda’s standard invocation limit. Running a Rails web server and a persistent background worker is one example. Amazon Elastic Compute Cloud
# 10. How could Lambda help your existing Rails application?
    In WeSIS, a user could request a CSV export and get an immediate “Export queued” response. Rails would send the export job to Amazon SQS, and Lambda could process it in the background and upload the finished file to S3. Once it’s ready, Rails could offer a temporary download link to the authorized user. This would let users keep working while their export runs, as long as the export fits within Lambda’s runtime limit.

