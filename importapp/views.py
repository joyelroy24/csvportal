from rest_framework.decorators import api_view, parser_classes,permission_classes,authentication_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status
import csv
import io
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse

from .models import UserAccount
from .serializers import UserAccountSerializer


@api_view(["POST"])
@authentication_classes([])
@permission_classes([AllowAny])
def import_users_csv(request):
    file     = request.FILES.get("file")

    if not file:
        return Response({"error": "No file uploaded."}, status=status.HTTP_400_BAD_REQUEST)
    if not file.name.lower().endswith(".csv"):
        return Response({"error": "Only CSV files are allowed."}, status=status.HTTP_400_BAD_REQUEST)

    reader = csv.DictReader(io.TextIOWrapper(file, encoding='utf-8'))


    # check the field required exist in csv file
    required_cols = {"name", "email", "age"}
    print(reader.fieldnames)
    
    if not required_cols.issubset(set(reader.fieldnames or [])):
        return Response({"error": "CSV must have columns: name, email, age"},
                        status=status.HTTP_400_BAD_REQUEST)

    created_user_count = 0
    errors = []  

    for idx, row in enumerate(reader, start=2): 
        serializer = UserAccountSerializer(data=row)
        if serializer.is_valid():
            serializer.save()
            created_user_count += 1
        else:
            errors.append({
                "row": idx,                       
                "data": row,                      
                "validation_errors": serializer.errors
            })

    return Response({
        "saved_records": created_user_count,
        "rejected_records": len(errors),
        "rejected_details": errors
    }, status=status.HTTP_200_OK)


