#  AWS Lambda Thumbnail Generator

This project automatically generates thumbnails for images uploaded to an S3 bucket using an AWS Lambda function.  
Infrastructure is managed with **Terraform**.

---

##  Workflow
1. Upload an image to the **original image bucket** (`cp-original-image-bucket-123`).
2. The **Lambda function** (`thumbnail_generation_lambda`) is triggered.
3. A resized thumbnail is saved to the **thumbnail bucket** (`cp-thumbnail-image-bucket-123`).
4. Logs and monitoring are available in **CloudWatch Logs**.

---

## Resources Created
- **IAM Policy** → `thumbnail_s3_policy`
- **IAM Role** → `thumbnail_lambda_role`
- **Lambda Function** → `thumbnail_generation_lambda`
- **S3 Buckets**:
  - `cp-original-image-bucket-123` (input images)
  - `cp-thumbnail-image-bucket-123` (output thumbnails)
- **CloudWatch Log Group** → `/aws/lambda/thumbnail_generation_lambda`

---

## Terraform Deployment

### 1️⃣ Initialize Terraform
```bash
terraform init
```
### 2️⃣ Validate Configuration
bash
Copy code
terraform validate
### 3️⃣ Preview Infrastructure Changes
bash
Copy code
terraform plan -out=tfplan
### 4️⃣ Apply Infrastructure Changes
bash
Copy code
terraform apply tfplan
### 5️⃣ Destroy Infrastructure (optional)
bash
terraform destroy
## AWS CLI Validation Commands
Verify IAM Policy
```bash
aws iam list-policies --query 'Policies[?PolicyName == `thumbnail_s3_policy`]'
```
Verify IAM Role
```bash
aws iam list-roles --query 'Roles[?RoleName == `thumbnail_lambda_role`]'
```
Verify Lambda Function
```bash
aws lambda list-functions --query 'Functions[?FunctionName == `thumbnail_generation_lambda`]'
```
 Check S3 Buckets
```bash
aws s3 ls | grep cp-
```
List contents of original image bucket:
```bash
aws s3 ls s3://cp-original-image-bucket-123
```
List contents of thumbnail bucket:
```bash
aws s3 ls s3://cp-thumbnail-image-bucket-123
```
CloudWatch Logs
Describe the log group:
```bash
aws logs describe-log-groups --query 'logGroups[?logGroupName == `/aws/lambda/thumbnail_generation_lambda`]'
```
Stream logs in real time:
```bash
aws logs tail /aws/lambda/thumbnail_generation_lambda
```
Test the Workflow
Upload a test image to the original bucket:

```bash
aws s3 cp high_resolution_image.jpeg s3://cp-original-image-bucket-123
```
Tail Lambda logs to confirm execution:
```bash
aws logs tail /aws/lambda/thumbnail_generation_lambda
```
Verify that the image exists in the source bucket:
```bash
aws s3 ls s3://cp-original-image-bucket-123
```
Verify that the generated thumbnail exists in the processed bucket:
```bash
aws s3 ls s3://cp-thumbnail-image-bucket-123
```
##📌 Notes
Thumbnails are resized to 500x500 px max while preserving aspect ratio.

PNG images with transparency are preserved as PNG.


JPEG images are optimized and stored as JPEG thumbnails.
