from datetime import date
class AnalyticsService:
    def __init__(self):
        self._schemas = {}
        self.metrics = {}

    def register(self, schema):
        self._schemas[schema["team"]] = schema
        self.metrics[schema["team"]] = schema.get("metrics", {})



analytics_service = AnalyticsService()
performance_review_example = {
    "team": "performance_review",
    "table": "performance_review",
    "columns": {
        "pk": "id",
        "fields": {
            "period": {
                "type": date,
                "db_name": "period"
            },
            "score": {
                "type": float,
                "db_name": "score"
            },
            "status": {
                "type": str,
                "db_name": "status"
            }
        },
        "foreign_keys": {
            "employee": {
                "table": "employee",
                "db_name": "employee_id"
            },
        }
    },
    "metrics": {
        "performance_review.avg_score": "avg(performance_review.score)",
        "performance_review.count": "count(performance_review.id)"
    },
    "aggregations": {
        "department": {
            "type": str,
            "db_name": "department_id",
            "select": "department.name",
        },
        "period": {
            "type": date,
            "db_name": "period",
            "select": "DATE_TRUNC(quarter, performance_review.period)",
        }
    }

}
