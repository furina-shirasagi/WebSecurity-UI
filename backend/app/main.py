from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import logging

from app.config import settings
from app.api import api_router
from app.core.websocket_manager import websocket_manager
from app.services.traffic_collector import traffic_collector
from app.services.threat_detector import threat_detector

# 配置日志
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format=settings.LOG_FORMAT
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    应用生命周期管理
    """
    # 启动时
    logger.info("启动网络流量监控系统...")
    
    # 启动流量采集器
    await traffic_collector.start()
    logger.info("流量采集器已启动")
    
    # 启动威胁检测器
    await threat_detector.start()
    logger.info("威胁检测器已启动")
    
    yield
    
    # 关闭时
    logger.info("关闭网络流量监控系统...")
    
    # 停止流量采集器
    await traffic_collector.stop()
    logger.info("流量采集器已停止")
    
    # 停止威胁检测器
    await threat_detector.stop()
    logger.info("威胁检测器已停止")

# 创建FastAPI应用
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    lifespan=lifespan
)

# 配置CORS
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# 挂载静态文件
app.mount("/static", StaticFiles(directory="static"), name="static")

# 包含API路由
app.include_router(api_router, prefix=settings.API_V1_PREFIX)

@app.get("/")
async def root():
    """
    根路径
    """
    return {
        "message": "欢迎使用网络流量监控与态势感知系统",
        "version": settings.PROJECT_VERSION,
        "docs": "/api/docs"
    }

@app.get("/health")
async def health_check():
    """
    健康检查端点
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }