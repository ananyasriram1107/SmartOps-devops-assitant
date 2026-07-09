from backend.data_sources.payments import get_failed_payments_by_gateway
from backend.data_sources.logs import (
    get_api_error_logs,
    get_slow_api_requests,
)
from backend.data_sources.deployments import (
    get_failed_deployments,
    get_recent_deployments,
    get_deployment_history,
)

FUNCTIONS = {
    "get_failed_payments_by_gateway": get_failed_payments_by_gateway,
    "get_api_error_logs": get_api_error_logs,
    "get_slow_api_requests": get_slow_api_requests,
    "get_failed_deployments": get_failed_deployments,
    "get_recent_deployments": get_recent_deployments,
    "get_deployment_history": get_deployment_history,
}