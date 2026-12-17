1. What is AWS IAM?
   AWS Identity and Access Management (IAM) controls access to AWS resources. It lets you define which people, applications, and AWS services can perform specific actions, such as reading files from an S3 bucket or stopping an EC2 instance. AWS Identity and Access Management
2. What is the difference between authentication and authorization?
   Authentication verifies who you are. Authorization determines what you’re allowed to do. For example, signing in verifies your identity. IAM then checks whether you have permission to delete an S3 object. AWS Identity and Access Management
3. What is an IAM user?
   An IAM user is a named identity created inside an AWS account. It can have a console password, access keys, or both. For routine employee access, AWS recommends signing in through a central identity provider and using temporary credentials. AWS Identity and Access Management
4. What is an IAM group?
   An IAM group is a collection of IAM users that share permissions. For example, you can give a Developers group permission to read CloudWatch logs, and every IAM user in that group inherits the permission. AWS Identity and Access Management
5. What is an IAM role?
   An IAM role is an identity that a trusted person, application, or AWS service can assume to get temporary credentials. Its trust policy defines who can assume it, and its permissions policies define what they can do while using it. AWS Identity and Access Management
6. What is the difference between a role and a user?
   An IAM user is a persistent identity that can have its own long-lived credentials. A role is an identity that an authorized caller assumes for a session using temporary credentials that expire. For example, EC2 can assume a role whenever an application on the instance needs to call AWS. AWS Identity and Access Management
7. What is the principle of least privilege?
   Give each identity only the permissions it needs to do its job. If Rails only needs to upload CSV exports, I’d grant s3:PutObject under the exports/ prefix of one bucket. That permission covers the task without granting access to delete files or manage the bucket. AWS Identity and Access Management
8. Why should an EC2 instance use an IAM role?
   A role lets applications on EC2 get temporary, automatically refreshed credentials. For example, the AWS SDK in Rails can use the instance role to upload files to S3 without storing a long-lived access key in the application configuration. Amazon Elastic Compute Cloud
9. What is MFA?
   Multi-factor authentication requires more than one type of evidence to verify your identity. For example, you might enter your password and then confirm the sign-in with a hardware security key. This helps protect the account if someone steals your password. AWS Identity and Access Management
10. Why should AWS credentials never be committed to GitHub?
    Anyone who obtains a valid access key and its secret can use the AWS permissions attached to it. That could expose data or generate unexpected charges. Deleting the key from the latest version of a file leaves it in earlier Git commits. If a key is committed, treat it as exposed and revoke it promptly. For GitHub Actions, use OpenID Connect (OIDC) to assume an IAM role with temporary credentials.
