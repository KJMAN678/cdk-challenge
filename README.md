### CDK で lambda 関数をデプロイ

- lambda_code/lambda_stack.py ... デプロイ用の詳細設定ファイル
- lambda_code/index.js ... lambda 関数で実際に実行するコード
- app.py ... 実行ファイル

```sh
$ cdk init app --language python
$ touch pyproject.toml

[project]
name = "cdk-challenge"
version = "0.1.0"
description = "CDK Challenge"
readme = "README.md"
requires-python = ">=3.13,<3.14"
dependencies = []

$ uv add -r requirements.txt
$ uv add --dev -r requirements-dev.txt
$ rm requirements.txt
$ rm requirements-dev.txt

$ uv sync --dev

# 環境変数
$ brew install direnv
$ touch .envrc
$ cp .envrc.example .envrc
$ direnv allow

# profile の設定
- IAM -> ユーザー -> ユーザー名選択 -> セキュリティ認証情報タブ でアカウントキーを作成
  - 下記のコマンド実行時にアクセスキーIDとシークレットキーを入力
  - default output format
$ aws configure
- `.aws/config / や `.aws/credencials`を見るとprofile name がわかるので、.envrc に反映する

# 生成された CloudFormation を目視で確認
$ uv run cdk synth

# デプロイされたスタックとローカルの差分を確認
$ uv run cdk diff \
  --profile $AWS_PROFILE_NAME \
  --region ap-northeast-1

# 初期設定
$ uv run cdk bootstrap \
  --profile $AWS_PROFILE_NAME \
  --region ap-northeast-1

# デプロイ
$ uv run cdk deploy \
  --profile $AWS_PROFILE_NAME \
  --region ap-northeast-1

# クリーンアップ
$ uv run cdk destroy \
  --profile $AWS_PROFILE_NAME \
  --region ap-northeast-1
```

- ruff
```sh
$ uv run ruff check . --fix
$ uv run ruff format .
```

- aws-cdk-lib のバージョン確認
```sh
$ uv pip show aws-cdk-lib
```

### 参考
- [Python での AWS CDK の使用](https://docs.aws.amazon.com/ja_jp/cdk/v2/guide/work-with-cdk-python.html)
- [AWS CDK を使用した Lambda 関数のデプロイ](https://docs.aws.amazon.com/ja_jp/lambda/latest/dg/lambda-cdk-tutorial.html)
