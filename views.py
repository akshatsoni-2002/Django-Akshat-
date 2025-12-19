from django.shortcuts import render

# Create your views here.


# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Employee
from .serializers import EmployeeSerializer


@api_view(["GET", "POST"])
def employee_list_create(request):

    # GET all employees
    if request.method == "GET":
        employees = Employee.objects.all().order_by("-id")
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    # POST create employee
    if request.method == "POST":
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


@api_view(["GET", "PUT", "DELETE"])
def employee_detail(request, id):

    try:
        employee = Employee.objects.get(id=id)
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)

    # GET single employee
    if request.method == "GET":
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)

    # UPDATE employee
    if request.method == "PUT":
        serializer = EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    # DELETE employee
    if request.method == "DELETE":
        employee.delete()
        return Response({"message": "Employee deleted successfully"})
