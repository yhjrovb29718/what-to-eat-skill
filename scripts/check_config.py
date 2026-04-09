#!/usr/bin/env python3
"""
配置检查脚本 - 验证 API Key 是否正确配置
"""

import os
import sys
import requests

def check_api_key():
    """检查高德 API Key 配置"""
    key = os.getenv("AMAP_API_KEY", "").strip()
    
    if not key:
        print("❌ 未配置 AMAP_API_KEY")
        print("\n请配置环境变量：")
        print("  export AMAP_API_KEY=你的高德Web服务API_Key")
        print("\n或根据你使用的 Agent 配置（如 Hermes 在 ~/.hermes/.env）")
        print("\n申请地址: https://console.amap.com/dev/key/app")
        return False
    
    print(f"✅ AMAP_API_KEY 已配置: {key[:8]}...{key[-4:]}")
    return True

def test_api_call():
    """测试 API 是否可用"""
    key = os.getenv("AMAP_API_KEY", "").strip()
    if not key:
        return False
    
    print("\n测试 API 连接...")
    
    # 测试地理编码 API
    test_url = f"https://restapi.amap.com/v3/geocode/geo?key={key}&address=三里屯&city=北京"
    
    try:
        resp = requests.get(test_url, timeout=10)
        data = resp.json()
        
        if data.get("status") == "1":
            print("✅ 地理编码 API 测试成功")
            return True
        else:
            print(f"❌ API 返回错误: {data.get('info', '未知错误')}")
            return False
    except Exception as e:
        print(f"❌ API 调用失败: {e}")
        return False

def main():
    print("=" * 50)
    print("「今天吃什么」Skill 配置检查")
    print("=" * 50)
    
    key_ok = check_api_key()
    
    if key_ok:
        api_ok = test_api_call()
        
        if api_ok:
            print("\n" + "=" * 50)
            print("🎉 配置完成，可以正常使用！")
            print("=" * 50)
            return 0
    
    return 1

if __name__ == "__main__":
    sys.exit(main())