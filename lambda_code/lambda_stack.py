from aws_cdk import (
    Stack,
    Duration,
    aws_lambda as _lambda,
    aws_ec2 as ec2,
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
