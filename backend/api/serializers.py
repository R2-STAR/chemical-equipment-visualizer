from rest_framework import serializers
from .models import Dataset
import pandas as pd
import io

class DatasetSerializer(serializers.ModelSerializer):
    file = serializers.FileField(write_only=True)  # Temporary field for CSV upload

    class Meta:
        model = Dataset
        fields = ['filename', 'uploaded_at', 'summary', 'file']
        read_only_fields = ['uploaded_at', 'summary', 'filename']

    def create(self, validated_data):
        uploaded_file = validated_data.pop('file')
        # Read CSV into pandas
        df = pd.read_csv(uploaded_file)
        summary = df.describe().to_dict()  # Simple summary
        dataset = Dataset.objects.create(
            filename=uploaded_file.name,
            summary=summary
        )
        return dataset
