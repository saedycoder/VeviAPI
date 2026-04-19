from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import Dict, List

from database import get_db
from api.security import get_current_user
from database import ApiRequest, User

router = APIRouter()

@router.get("/usage/trends")
async def get_usage_trends(
    period: str = Query("today", description="时间段: today, week, month"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Dict:
    """获取使用趋势数据"""
    from datetime import timezone, timedelta
    
    now = datetime.utcnow()
    # 中国时区是 UTC+8
    tz = timezone(timedelta(hours=8))
    now_local = now.astimezone(tz)
    
    if period == "today":
        # 今日按小时统计
        start_time_local = datetime(now_local.year, now_local.month, now_local.day)
        start_time_utc = (start_time_local - timedelta(hours=8)).replace(tzinfo=None)
        num_points = 24
        time_format = "%H:00"
        
        def get_point_time(i):
            return start_time_utc + timedelta(hours=i)
    elif period == "week":
        # 本周按天统计
        start_time_local = now_local - timedelta(days=now_local.weekday())
        start_time_local = datetime(start_time_local.year, start_time_local.month, start_time_local.day)
        start_time_utc = (start_time_local - timedelta(hours=8)).replace(tzinfo=None)
        num_points = 7
        time_format = "%m-%d"
        
        def get_point_time(i):
            return start_time_utc + timedelta(days=i)
    else:  # month
        # 本月按天统计
        start_time_local = datetime(now_local.year, now_local.month, 1)
        start_time_utc = (start_time_local - timedelta(hours=8)).replace(tzinfo=None)
        num_points = now_local.day
        time_format = "%m-%d"
        
        def get_point_time(i):
            return start_time_utc + timedelta(days=i)
    
    # 查询每个时间段的数据
    labels = []
    requests_data = []
    tokens_data = []
    cost_data = []
    
    for i in range(num_points):
        point_start = get_point_time(i)
        if period == "today":
            point_end = point_start + timedelta(hours=1)
        else:
            point_end = point_start + timedelta(days=1)
        
        # 生成本地时间标签
        point_start_local = point_start + timedelta(hours=8)
        labels.append(point_start_local.strftime(time_format))
        
        # 查询该时间段的数据
        requests = db.query(func.count(ApiRequest.id)).filter(
            ApiRequest.user_id == current_user.id,
            ApiRequest.created_at >= point_start,
            ApiRequest.created_at < point_end
        ).scalar() or 0
        
        tokens = db.query(func.sum(ApiRequest.total_tokens)).filter(
            ApiRequest.user_id == current_user.id,
            ApiRequest.created_at >= point_start,
            ApiRequest.created_at < point_end
        ).scalar() or 0
        
        cost = db.query(func.sum(ApiRequest.cost)).filter(
            ApiRequest.user_id == current_user.id,
            ApiRequest.created_at >= point_start,
            ApiRequest.created_at < point_end
        ).scalar() or 0.0
        
        requests_data.append(requests)
        tokens_data.append(tokens)
        cost_data.append(round(cost, 6))
    
    return {
        "labels": labels,
        "requests": requests_data,
        "tokens": tokens_data,
        "cost": cost_data
    }

@router.get("/usage/stats")
async def get_usage_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Dict:
    """获取使用统计数据"""
    from datetime import timezone, timedelta
    
    now = datetime.utcnow()
    # 中国时区是 UTC+8
    tz = timezone(timedelta(hours=8))
    now_local = now.astimezone(tz)
    
    today_start_local = datetime(now_local.year, now_local.month, now_local.day)
    today_start_utc = (today_start_local - timedelta(hours=8)).replace(tzinfo=None)
    
    month_start_local = datetime(now_local.year, now_local.month, 1)
    month_start_utc = (month_start_local - timedelta(hours=8)).replace(tzinfo=None)
    
    # 今日请求数
    today_requests = db.query(func.count(ApiRequest.id)).filter(
        ApiRequest.user_id == current_user.id,
        ApiRequest.created_at >= today_start_utc
    ).scalar() or 0
    
    # 本月请求数
    month_requests = db.query(func.count(ApiRequest.id)).filter(
        ApiRequest.user_id == current_user.id,
        ApiRequest.created_at >= month_start_utc
    ).scalar() or 0
    
    # 今日Token消耗
    today_tokens = db.query(func.sum(ApiRequest.total_tokens)).filter(
        ApiRequest.user_id == current_user.id,
        ApiRequest.created_at >= today_start_utc
    ).scalar() or 0
    
    # 本月Token消耗
    month_tokens = db.query(func.sum(ApiRequest.total_tokens)).filter(
        ApiRequest.user_id == current_user.id,
        ApiRequest.created_at >= month_start_utc
    ).scalar() or 0
    
    # 累计Token消耗（所有时间）
    total_tokens = db.query(func.sum(ApiRequest.total_tokens)).filter(
        ApiRequest.user_id == current_user.id
    ).scalar() or 0
    
    # 今日消费
    today_cost = db.query(func.sum(ApiRequest.cost)).filter(
        ApiRequest.user_id == current_user.id,
        ApiRequest.created_at >= today_start_utc
    ).scalar() or 0.0
    
    # 本月消费
    month_cost = db.query(func.sum(ApiRequest.cost)).filter(
        ApiRequest.user_id == current_user.id,
        ApiRequest.created_at >= month_start_utc
    ).scalar() or 0.0
    
    # 计算累计消费（所有时间）
    total_cost = db.query(func.sum(ApiRequest.cost)).filter(
        ApiRequest.user_id == current_user.id
    ).scalar() or 0.0
    
    return {
        "today_requests": today_requests,
        "month_requests": month_requests,
        "today_tokens": today_tokens,
        "month_tokens": month_tokens,
        "total_tokens": total_tokens,
        "today_cost": round(today_cost, 2),
        "month_cost": round(month_cost, 2),
        "total_cost": round(total_cost, 2)
    }

@router.get("/usage/model-stats")
async def get_model_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> List[Dict]:
    """获取模型使用统计"""
    # 按模型分组统计
    model_stats = db.query(
        ApiRequest.model,
        func.count(ApiRequest.id).label('request_count'),
        func.sum(ApiRequest.total_tokens).label('total_tokens'),
        func.sum(ApiRequest.cost).label('total_cost')
    ).filter(
        ApiRequest.user_id == current_user.id,
        ApiRequest.model.isnot(None)
    ).group_by(ApiRequest.model).all()
    
    # 计算总费用以计算占比
    total_cost = sum(stat.total_cost or 0 for stat in model_stats)
    
    result = []
    for stat in model_stats:
        cost = stat.total_cost or 0
        percentage = (cost / total_cost * 100) if total_cost > 0 else 0
        result.append({
            "model": stat.model or "unknown",
            "request_count": stat.request_count or 0,
            "total_tokens": stat.total_tokens or 0,
            "total_cost": round(cost, 6),
            "percentage": round(percentage, 2)
        })
    
    # 按费用降序排序
    result.sort(key=lambda x: x["total_cost"], reverse=True)
    return result

@router.get("/usage/logs")
async def get_usage_logs(
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取详细的请求日志"""
    requests = db.query(ApiRequest).filter(
        ApiRequest.user_id == current_user.id
    ).order_by(ApiRequest.created_at.desc()).offset(offset).limit(limit).all()
    
    total = db.query(func.count(ApiRequest.id)).filter(
        ApiRequest.user_id == current_user.id
    ).scalar() or 0
    
    return {
        "total": total,
        "logs": [
            {
                "id": req.id,
                "created_at": req.created_at.isoformat() if req.created_at else None,
                "model": req.model or "unknown",
                "endpoint": req.endpoint,
                "prompt_tokens": req.prompt_tokens or 0,
                "completion_tokens": req.completion_tokens or 0,
                "total_tokens": req.total_tokens or 0,
                "cost": round(req.cost or 0, 6),
                "status_code": req.status_code
            }
            for req in requests
        ]
    }

@router.get("/usage/recent")
async def get_recent_usage(
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取最近的使用记录"""
    recent_requests = db.query(ApiRequest).filter(
        ApiRequest.user_id == current_user.id
    ).order_by(ApiRequest.created_at.desc()).limit(limit).all()
    
    return [
        {
            "id": req.id,
            "created_at": req.created_at.isoformat() if req.created_at else None,
            "model": req.model or "unknown",
            "endpoint": req.endpoint,
            "total_tokens": req.total_tokens,
            "cost": round(req.cost or 0, 6)
        }
        for req in recent_requests
    ]
