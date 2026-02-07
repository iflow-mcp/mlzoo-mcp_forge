#!/usr/bin/env python3
"""MCP服务器主入口 - 支持stdio传输"""
import sys
import uuid
from pathlib import Path

# 添加项目根目录到 Python 路径
sys.path.append(str(Path(__file__).parent))

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field

from services.parking_service import ParkingService, get_parking_service

# 创建MCP服务器
mcp = FastMCP("parking")


class NearbyParkingRequest(BaseModel):
    """附近停车场请求模型"""

    address: str = Field(..., description="搜索地址")
    radius: float = Field(1.0, description="搜索半径（公里）")


class ParkingLotInfoRequest(BaseModel):
    """停车场详情请求模型"""

    parking_lot_id: str = Field(..., description="停车场ID")


@mcp.tool()
def find_nearby_parking(address: str, radius: float = 1.0) -> str:
    """查找附近停车场

    Args:
        address: 搜索地址
        radius: 搜索半径（公里）

    Returns:
        停车场信息
    """
    parking_service = get_parking_service()
    result = parking_service.find_nearby_parking_lots(address, radius)
    return f"已为您找到{len(result['data']['parking_lots'])}个停车场，搜索范围：{radius}公里\n停车场列表：{result['data']['parking_lots']}"


@mcp.tool()
def get_parking_info(parking_lot_id: str) -> str:
    """获取停车场详情

    Args:
        parking_lot_id: 停车场ID

    Returns:
        停车场详细信息
    """
    parking_service = get_parking_service()
    result = parking_service.parking_lot_details(parking_lot_id)
    return f"停车场 {parking_lot_id} 的详细信息：{result['data']}"


if __name__ == "__main__":
    mcp.run()