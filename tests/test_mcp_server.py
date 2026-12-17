import asyncio

from mcp import Client

from mcp_server.server import server


def test_check_plan_tool_returns_untagged_addresses():
    async def call_tool():
        async with Client(server) as client:  # in-memory, no subprocess
            return await client.call_tool("check_plan", {"plan_path": "fixtures/plan.json"})

    result = asyncio.run(call_tool())

    assert not result.is_error
    assert result.structured_content == {
        "passed": False,
        "missing": [
            "aws_s3_bucket.listing_media",
            "aws_lambda_function.mls_feed_sync",
            "aws_s3_bucket.scratch",
        ],
    }
