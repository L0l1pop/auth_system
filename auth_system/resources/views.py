from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from user.permissions import IsAdmin


class DocumentListView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        mock_documents = [
            {
                'id': 1,
                'title': 'Договор поставки №123',
                'author': 'Иванов И.И.',
                'date': '2025-11-01',
                'status': 'active'
            },
            {
                'id': 2,
                'title': 'Отчет за квартал',
                'author': 'Петров П.П.',
                'date': '2025-11-15',
                'status': 'draft'
            },
            {
                'id': 3,
                'title': 'Презентация для клиента',
                'author': 'Сидоров С.С.',
                'date': '2025-11-20',
                'status': 'active'
            },
        ]
        
        return Response({
            'count': len(mock_documents),
            'results': mock_documents,
            'user': {
                'email': request.user.email,
                'is_admin': request.user.is_admin
            }
        })


class DocumentCreateView(APIView):
    permission_classes = [IsAdmin]
    
    def post(self, request):
        title = request.data.get('title', 'Без названия')
        content = request.data.get('content', '')
        
        mock_document = {
            'id': 4,
            'title': title,
            'content': content,
            'author': f'{request.user.first_name} {request.user.last_name}',
            'date': '2025-11-23',
            'status': 'draft'
        }
        
        return Response({
            'message': 'Документ успешно создан',
            'document': mock_document
        }, status=status.HTTP_201_CREATED)


class DocumentDeleteView(APIView):
    permission_classes = [IsAdmin]
    
    def delete(self, request, pk):
        return Response({
            'message': f'Документ {pk} успешно удален',
            'deleted_by': request.user.email
        }, status=status.HTTP_200_OK)


class ReportListView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        mock_reports = [
            {
                'id': 1,
                'name': 'Финансовый отчет Q3 2025',
                'type': 'financial',
                'date': '2025-10-01',
                'status': 'approved'
            },
            {
                'id': 2,
                'name': 'Отчет по продажам ноябрь',
                'type': 'sales',
                'date': '2025-11-01',
                'status': 'pending'
            },
            {
                'id': 3,
                'name': 'Аналитический отчет',
                'type': 'analytics',
                'date': '2025-11-20',
                'status': 'draft'
            }
        ]
        
        return Response({
            'count': len(mock_reports),
            'results': mock_reports
        })


class ReportCreateView(APIView):
    permission_classes = [IsAdmin]
    
    def post(self, request):
        name = request.data.get('name', 'Новый отчет')
        report_type = request.data.get('type', 'general')
        
        mock_report = {
            'id': 4,
            'name': name,
            'type': report_type,
            'date': '2025-11-23',
            'status': 'draft',
            'created_by': request.user.email
        }
        
        return Response({
            'message': 'Отчет успешно создан',
            'report': mock_report
        }, status=status.HTTP_201_CREATED)


class AdminOnlyView(APIView):
    permission_classes = [IsAdmin]
    
    def get(self, request):
        return Response({
            'message': 'Вы администратор! У вас есть доступ к этому ресурсу',
            'admin_email': request.user.email
        })
