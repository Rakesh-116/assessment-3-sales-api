import azure.functions as func
from azure.storage.blob import BlobServiceClient
import pandas as pd
from io import BytesIO
import os
import json

app = func.FunctionApp()

@app.route(route="sales_kpis", auth_level=func.AuthLevel.ANONYMOUS)
def sales_kpis(req: func.HttpRequest) -> func.HttpResponse:

    try:
        # Connect to the storage account used by the Function App
        connection_string = os.environ["AzureWebJobsStorage"]

        blob_service_client = BlobServiceClient.from_connection_string(
            connection_string
        )

        # Read monthly revenue Parquet file
        blob_client = blob_service_client.get_blob_client(
            container="sales-data",
            blob="monthly_revenue.parquet"
        )

        data = blob_client.download_blob().readall()

        # Convert Parquet to DataFrame
        df = pd.read_parquet(BytesIO(data))

        # Return the KPI data as JSON
        result = df.to_dict(orient="records")

        return func.HttpResponse(
            json.dumps(result, default=str),
            status_code=200,
            mimetype="application/json"
        )

    except Exception as e:
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            status_code=500,
            mimetype="application/json"
        )
