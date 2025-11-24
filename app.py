#!/usr/bin/env python3

import aws_cdk as cdk

# 作成した lambda_code / lambda_stack の MyLambdaCdkStack クラスを import
from lambda_code.lambda_stack import MyLambdaCdkStack

app = cdk.App()
MyLambdaCdkStack(
    app,
    "MyLambdaCdkStack",
)

app.synth()
