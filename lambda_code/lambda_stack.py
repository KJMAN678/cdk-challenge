from aws_cdk import (
    Stack,
    Duration,
    aws_lambda as _lambda,
    aws_ec2 as ec2,
    aws_rds as rds,
    aws_ecr as ecr,
    aws_s3 as s3,
)
from constructs import Construct


class MyLambdaCdkStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # VPC を作る（restrictDefaultSecurityGroup を効かせる）
        # 自動で lambda が作成される
        vpc = ec2.Vpc(
            self,
            "CdkChallengeVpc",
            max_azs=2,
            nat_gateways=0,
            # 明示的に true にしておくと Feature Flag 無しでも動く
            # restrict_default_security_group=True,
        )

        # Lambda Function 定義
        my_function = _lambda.Function(
            self,
            "MyFunction",
            # ここで Node.js 22.x を指定
            runtime=_lambda.Runtime.NODEJS_22_X,
            # index.js の exports.handler
            handler="index.handler",
            # ファイルのあるディレクトリ名を指定
            code=_lambda.Code.from_asset("lambda_code"),
            memory_size=256,
            timeout=Duration.seconds(10),
            description="Sample Lambda created by AWS CDK (Python)",
            vpc=vpc,  # VPC 内に配置
        )

        # RDS用のセキュリティグループを作成
        rds_security_group = ec2.SecurityGroup(
            self,
            "RdsSecurityGroup",
            vpc=vpc,
            description="Security group for RDS MySQL instance",
            allow_all_outbound=False,
        )

        # LambdaからRDSへのアクセスを許可
        rds_security_group.add_ingress_rule(
            peer=my_function.connections.security_groups[0],
            connection=ec2.Port.tcp(3306),
            description="Allow MySQL access from Lambda",
        )

        # RDS MySQLインスタンスを作成
        rds_instance = rds.DatabaseInstance(
            self,
            "CdkChallengeRds",
            engine=rds.DatabaseInstanceEngine.mysql(
                version=rds.MysqlEngineVersion.VER_8_0
            ),
            instance_type=ec2.InstanceType.of(
                ec2.InstanceClass.T3, ec2.InstanceSize.MICRO
            ),
            vpc=vpc,
            vpc_subnets=ec2.SubnetSelection(
                # subnet_type=ec2.SubnetType.PRIVATE_WITH_EGRESS,
                subnet_type=ec2.SubnetType.PRIVATE_ISOLATED
            ),
            security_groups=[rds_security_group],
            allocated_storage=20,
            storage_type=rds.StorageType.GP3,
            database_name="cdkchallenge",
            publicly_accessible=False,
            deletion_protection=False,
        )

        # ECRリポジトリを作成
        ecr_repository = ecr.Repository(
            self,
            "CdkChallengeEcr",
            repository_name="cdk-challenge-repo",
        )

        # S3バケットを作成
        s3_bucket = s3.Bucket(
            self,
            "CdkChallengeS3",
            bucket_name=None,  # 自動生成される名前を使用
            versioned=False,
            encryption=s3.BucketEncryption.S3_MANAGED,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
        )
