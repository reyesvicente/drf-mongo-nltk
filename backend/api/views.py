import os
from django.core.files.storage import default_storage
from rest_framework import status, generics
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import ExtractedData
from .serializers import ExtractedDataSerializer, FileUploadSerializer
from pdfminer.high_level import extract_text
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.tag import pos_tag

# Define the directory to store nltk data
nltk_data_path = os.path.join(os.path.dirname(__file__), 'nltk_data')
nltk.data.path.append(nltk_data_path)

# Download necessary datasets
nltk.download('punkt', download_dir=nltk_data_path)
nltk.download('averaged_perceptron_tagger', download_dir=nltk_data_path)
nltk.download('stopwords', download_dir=nltk_data_path)


class ExtractedDataView(generics.CreateAPIView):
    queryset = ExtractedData.objects.all()
    serializer_class = ExtractedDataSerializer
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        file_serializer = FileUploadSerializer(data=request.data)
        if file_serializer.is_valid():
            file = file_serializer.validated_data['file']
            file_path = default_storage.save(file.name, file)
            full_path = os.path.join(default_storage.location, file_path)

            text = extract_text(full_path)
            os.remove(full_path)  # remove the file after processing

            words = nltk.word_tokenize(text)
            pos_tags = nltk.pos_tag(words)
            nouns = [word for word, pos in pos_tags if pos.startswith('NN')]
            verbs = [word for word, pos in pos_tags if pos.startswith('VB')]

            # Save data to database or return as response
            return Response({'nouns': nouns, 'verbs': verbs}, status=status.HTTP_200_OK)
        else:
            return Response(file_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def perform_create(self, serializer):
        file = self.request.data.get('file')
        text = extract_text(file)
        words = word_tokenize(text)
        tagged_words = pos_tag(words)
        nouns = [word for word, pos in tagged_words if pos.startswith('NN')]
        verbs = [word for word, pos in tagged_words if pos.startswith('VB')]
        serializer.save(nouns=nouns, verbs=verbs)