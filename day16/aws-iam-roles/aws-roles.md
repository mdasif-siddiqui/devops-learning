1. What is an AWS IAM role?
   An IAM role is an AWS identity that a trusted user, application, or service can assume. When it assumes the role, it gets temporary credentials for a session and can use the permissions granted to that session. AWS Identity and Access Management
2. What is a trust policy?
   A trust policy defines who can assume a role and under what conditions. For example, an EC2 application role can trust the EC2 service, while a deployment role can trust GitHub Actions only for a specific repository and branch. docs.aws.amazon.com
3. What is a permissions policy?
   A permissions policy defines which actions are allowed or denied, on which AWS resources, and under what conditions. For example, a role can allow an application to upload files under exports/ in one S3 bucket. docs.aws.amazon.com
4. What is the difference between these two policies?
   The trust policy controls who can get a role session. The permissions policy controls what that session can do. For example, the trust policy lets EC2 assume the role, and the permissions policy lets the application on EC2 upload a file to S3. docs.aws.amazon.com
5. What is AWS STS?
   AWS Security Token Service (STS) issues temporary AWS credentials. For example, when AWS approves an AssumeRole request, STS returns credentials for the new role session. AWS Identity and Access Management
6. What are temporary credentials?
   They are an access key ID, a secret access key, and a session token that work together until they expire. On EC2, the AWS SDK can automatically retrieve and refresh the role’s credentials. AWS Identity and Access Management
7. Why should an EC2 application use an IAM role?
   It lets the application call AWS APIs without storing permanent access keys in its code or configuration. For example, Rails on EC2 can use the AWS SDK to upload CSV exports to S3 using temporary credentials. docs.aws.amazon.com
8. What is an instance profile?
   An instance profile is the AWS resource that holds an IAM role and lets you associate that role with an EC2 instance. It’s the link between the instance and the role whose credentials the application uses. AWS Identity and Access Management
9. How can GitHub Actions access AWS without permanent credentials?
   GitHub Actions can use OpenID Connect (OIDC). The workflow requests an identity token from GitHub, and AWS STS checks it against the role’s trust policy. If the claims match, STS issues temporary credentials through AssumeRoleWithWebIdentity. For example, you could restrict a deployment role to runs from main in your devops-learning repository. GitHub Docs
10. What is the principle of least privilege?
    Give a person or application only the access it needs. If a workflow only uploads build artifacts, grant it s3:PutObject for the artifact prefix in one bucket. Leave out permissions to delete objects or manage the bucket.
