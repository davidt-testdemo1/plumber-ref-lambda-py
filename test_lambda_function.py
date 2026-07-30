from lambda_function import lambda_handler


def test_returns_200():
    res = lambda_handler({"rawPath": "/"}, None)
    assert res["statusCode"] == 200
