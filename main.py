from analyticsQueryService import AnalyticsQueryService, example_query_data
from analyticsService import analytics_service, performance_review_example

def main():
  analytics_service.register(performance_review_example)

  query_service = AnalyticsQueryService(analytics_service, current_company=1, queryData=example_query_data)
  query_service.process_query()
    

if __name__ == "__main__":
  main()