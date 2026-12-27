from datetime import date, timedelta

yesterday = date.today() - timedelta(days=1)
formatted_date = yesterday.strftime("%d/%m/%Y")

FROM = formatted_date
TO = formatted_date
