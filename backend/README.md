# 网络流量监控与态势感知系统

## 项目概述
一个集流量采集、实时分析、可视化展示于一体的网络流量监控与网络态势感知系统Demo。

## 功能特性
- 📊 实时全景画像：展示全网实时吞吐量、活跃IP总数、应用协议分布
- 🎯 流量热点识别：按区域或交换机维度展示流量差异
- 🚨 安全威胁感知：实时检测DDoS、端口扫描、蠕虫病毒等威胁
- 🗺️ 攻击地图可视化：展示攻击源的地理分布
- 🔍 流量取证分析：提供类似Wireshark的Web版检索引擎

## 技术栈
### 前端
- Vue 3 + TypeScript
- Vite
- Element Plus
- ECharts
- Pinia
- Axios

### 后端
- Python FastAPI
- WebSocket
- SQLAlchemy
- PostgreSQL
- Redis
- InfluxDB
- Scapy

### 基础设施
- Docker
- Docker Compose
- Nginx

## 快速开始

### 1. 环境要求
- Docker & Docker Compose
- Node.js 18+
- Python 3.11+

### 2. 克隆项目
```bash
git clone <repository-url>
cd net-traffic-monitor