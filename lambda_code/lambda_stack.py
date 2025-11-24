from aws_cdk import (
    Stack,
    Duration,
    aws_lambda as _lambda,
)
from constructs import Construct


class MyLambdaCdkStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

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
        )
