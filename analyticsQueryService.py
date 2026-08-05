conditions_mapper = {
    "eq": "=",
    "neq": "!=",
    "gt": ">",
    "lt": "<",
    "gte": ">=",
    "lte": "<="
}


class AnalyticsQueryService:
    def __init__(self, analyticService, current_company, queryData):
        print("instance analytics query service")
        self.analyticsService = analyticService
        self.final_sql = ""
        self.queryData = queryData
        self.table = queryData["table"]
        self.company_id = current_company
    def process_query(self):
        queryData = self.queryData

            
        self.final_sql = "SELECT "

        for aggregation_obj in queryData["aggregations"]:
            aggregation = aggregation_obj["name"]
            aggregation_obj = self.analyticsService._schemas[self.table]["aggregations"][aggregation]
            if aggregation_obj["type"] == "date":
                granularity = aggregation_obj.get("granularity")
                self.final_sql += aggregation_obj["select"].format(granularity, self.table, aggregation_obj["db_name"]) + ", "
            else:
                self.final_sql += aggregation_obj["select"] + ", "

        self.process_metrics(queryData["metrics"])
        self.process_joins()
        self.process_where()

    def process_where(self):
        where_clause = "WHERE {}.company_id = {} ".format(self.table, self.company_id)
        for condition, filters in self.queryData["filters"].items():
            for field, value in filters.items():
                where_clause += "AND {} {} '{}' ".format(field, conditions_mapper[condition], value)
        self.final_sql += where_clause

    def process_metrics(self, metrics):
        for metric_obj in metrics:
            self.final_sql += self.analyticsService._schemas[self.table]["metrics"][metric_obj] + ", "
        self.final_sql += "FROM {} ".format(self.analyticsService._schemas[self.table]["table"])

    def process_joins(self):
        joins = self.analyticsService._schemas[self.table]["columns"]["foreign_keys"]
        if "employee" in joins:
            self.final_sql += "INNER JOIN employee ON employee.id = {}.{} INNER JOIN department ON department.id = employee.department_id ".format(self.table, joins["employee"]["db_name"]) 
        elif "department" in joins:
            self.final_sql += "INNER JOIN department ON department.id = {}.{} ".format(self.table, joins["department"]["db_name"])


example_query_data = {
    "table": "performance_review",
    "metrics": ["performance_review.avg_score", "performance_review.count"],
    "aggregations": [{"name": "department"}, {"name": "period", "granularity": "quarter"}],
    "filters": {
        "eq": {
            "performance_review.status": "completed"
        },
        "gte": {
            "performance_review.period": "2025-01-01"
        },
        "lte": {
            "performance_review.period": "2025-12-31"
        }
    }
}