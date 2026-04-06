from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status


class UserAPIView(APIView):
    def get(self, request, pk=None):
        if pk:
            data = {"id": pk, "name": "Edson", "last_name": "Ortiz", "email": "edson@gmail.com"}
            return Response(data, status=status.HTTP_200_OK)

        data = [
            {"id": 1, "name": "Edson"},
            {"id": 2, "name": "Maria"},
        ]
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        name = request.data.get("name")
        last_name = request.data.get("last_name")
        email = request.data.get("email")

        if not name:
            return Response(
                {"error": "name is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {"id": 1, "name": name, "last_name": last_name, "email": email},
            status=status.HTTP_201_CREATED
        )

    def put(self, request, pk=None):
        return Response(
            {
                "id": pk,
                "name": request.data.get("name"),
                "last_name": request.data.get("last_name"),
                "email": request.data.get("email")
            },
            status=status.HTTP_200_OK
        )

    def patch(self, request, pk=None):
        return Response(
            {
                "id": pk,
                "name": request.data.get("name", "Edson"),
                "last_name": request.data.get("last_name", "Ortiz"),
                "email": request.data.get("email", "edson@gmail.com")
            },
            status=status.HTTP_200_OK
        )

    def delete(self, request, pk=None):
        return Response(status=status.HTTP_204_NO_CONTENT)
    

class UserFullAPIView(APIView):
    def get(self, request):
        data = {
            "id": 1,
            "name": "Leanne Graham",
            "username": "Bret",
            "email": "Sincere@april.biz",
            "address": {
                "street": "Kulas Light",
                "suite": "Apt. 556",
                "city": "Gwenborough",
                "zipcode": "92998-3874",
                "geo": {
                    "lat": "-37.3159",
                    "lng": "81.1496"
                }
            },
            "phone": "1-770-736-8031 x56442",
            "website": "hildegard.org",
            "company": {
                "name": "Romaguera-Crona",
                "catchPhrase": "Multi-layered client-server neural-net",
                "bs": "harness real-time e-markets"
            }
        }
        return Response(data)
    

def get_users_service():
    return [
        {"id": 1, "name": "test User"}
    ]