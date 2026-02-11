from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponse
from .models import Dataset
import pandas as pd
import io

# You might need to install reportlab: pip install reportlab
from reportlab.pdfgen import canvas

class UploadCSV(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        file = request.FILES.get("file")
        if not file:
            return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            df = pd.read_csv(file)
            
            # 1. Validation: Ensure required columns exist
            required_cols = ["Type", "Flowrate", "Pressure", "Temperature"]
            if not all(col in df.columns for col in required_cols):
                return Response(
                    {"error": f"CSV must contain columns: {required_cols}"}, 
                    status=status.HTTP_400_BAD_REQUEST
                )

            # 2. Calculation (Added rounding for cleaner UI)
            summary = {
                "total": len(df),
                "avg_flowrate": round(df["Flowrate"].mean(), 2),
                "avg_pressure": round(df["Pressure"].mean(), 2),
                "avg_temperature": round(df["Temperature"].mean(), 2),
                "type_distribution": df["Type"].value_counts().to_dict()
            }

            # 3. Save to DB
            dataset = Dataset.objects.create(filename=file.name, summary=summary)

            # 4. History Management (Maintain last 5)
            if Dataset.objects.count() > 5:
                # Delete the oldest record based on upload time
                oldest = Dataset.objects.order_by("uploaded_at").first()
                if oldest:
                    oldest.delete()

            # Return the ID so the frontend can request a PDF for this specific file
            return Response({**summary, "id": dataset.id}, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({"error": f"Error processing file: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LatestSummary(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Safer way to get the last object (handles empty DB)
        dataset = Dataset.objects.order_by("uploaded_at").last()
        if dataset:
            return Response(dataset.summary)
        return Response({"error": "No data available"}, status=404)


class History(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Return summary in history so users can click and view old charts
        qs = Dataset.objects.order_by("-uploaded_at")[:5]
        return Response([
            {
                "id": d.id,
                "filename": d.filename, 
                "uploaded_at": d.uploaded_at,
                "summary": d.summary 
            }
            for d in qs
        ])

class GeneratePDF(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            dataset = Dataset.objects.get(pk=pk)
            summary = dataset.summary
            
            # Create the PDF object
            buffer = io.BytesIO()
            p = canvas.Canvas(buffer)
            
            # Draw content on the PDF
            p.drawString(100, 800, f"Chemical Equipment Report: {dataset.filename}")
            p.drawString(100, 780, "-" * 50)
            p.drawString(100, 760, f"Total Equipment Count: {summary['total']}")
            p.drawString(100, 740, f"Average Flowrate: {summary['avg_flowrate']}")
            p.drawString(100, 720, f"Average Pressure: {summary['avg_pressure']}")
            p.drawString(100, 700, f"Average Temperature: {summary['avg_temperature']}")
            
            p.drawString(100, 660, "Equipment Type Distribution:")
            y = 640
            for eq_type, count in summary['type_distribution'].items():
                p.drawString(120, y, f"- {eq_type}: {count}")
                y -= 20
                
            p.showPage()
            p.save()
            
            buffer.seek(0)
            return HttpResponse(buffer, content_type='application/pdf')
            
        except Dataset.DoesNotExist:
            return Response({"error": "Dataset not found"}, status=404)