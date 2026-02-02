from diagrams import Diagram, Cluster
from diagrams.aws.general import User
from diagrams.aws.network import CloudFront, APIGateway
from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.database import Dynamodb
from diagrams.aws.security import Cognito, IAM
from diagrams.aws.management import Cloudwatch
from diagrams.aws.ml import Sagemaker

# =========================================================
# AWS AI Learning Platform – Architecture Diagram
# Matches Eraser diagram exactly
# =========================================================

with Diagram(
    "AWS AI Learning Platform Architecture",
    filename="aws-web-app-architecture",
    direction="LR",
    show=False,
):

    # -------------------------
    # Clients
    # -------------------------
    user = User("User")

    with Cluster("Clients"):
        web = User("Web App")
        admin = User("Admin Dashboard")
        mobile = User("Mobile App")

    # -------------------------
    # Auth
    # -------------------------
    cognito = Cognito("Amazon Cognito")

    # -------------------------
    # Delivery & Hosting
    # -------------------------
    with Cluster("Delivery & Hosting"):
        amplify = CloudFront("AWS Amplify")
        cdn = CloudFront("CloudFront CDN")

    # -------------------------
    # API Layer
    # -------------------------
    api = APIGateway("API Gateway")

    # -------------------------
    # Serverless Functions
    # -------------------------
    with Cluster("Serverless Functions"):
        user_service = Lambda("User Service")
        learning_service = Lambda("Learning Service")
        content_service = Lambda("Content Service")

    # -------------------------
    # AI Services (Logical Cluster)
    # -------------------------
    with Cluster("AI Services"):
        sagemaker = Sagemaker("SageMaker\n(Personalization,\nAnalysis)")
        bedrock = Sagemaker("Bedrock\n(LLM Generation)")

    # -------------------------
    # Data Stores
    # -------------------------
    with Cluster("Data Stores"):
        dynamo = Dynamodb("DynamoDB")
        s3 = S3("S3\nContent Storage")
        vector_db = S3("OpenSearch / Vector DB\n(Logical)")

    # -------------------------
    # Monitoring & Security
    # -------------------------
    with Cluster("Monitoring & Security"):
        iam = IAM("IAM")
        logs = Cloudwatch("CloudWatch")

    # =========================================================
    # Connections (Exact flow from Eraser)
    # =========================================================

    user >> web
    user >> admin
    user >> mobile

    web >> amplify
    admin >> amplify
    mobile >> amplify

    amplify >> cdn >> api

    cognito >> api

    api >> user_service
    api >> learning_service
    api >> content_service

    # Data flows
    user_service >> dynamo
    learning_service >> dynamo
    content_service >> s3

    # AI flows
    learning_service >> sagemaker
    learning_service >> bedrock
    content_service >> bedrock

    # Vector / semantic search (logical)
    content_service >> vector_db

    # Monitoring
    api >> logs
    user_service >> logs
    learning_service >> logs
    content_service >> logs
