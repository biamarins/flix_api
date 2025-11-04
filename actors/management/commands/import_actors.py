import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from actors.models import Actor


class Command(BaseCommand):

    def add_arguments(self, parser):  # Adiciona argumento/parametro no comando.
        parser.add_argument(
            'file_name',
            type=str,
            help='Nome do arquivo CSV com atores'  # Explicação do que é pra receber.
        )

    def handle(self, *args, **options):  # Lógica do comando.
        file_name = options['file_name']

        with open(file_name, 'r', encoding='utf-8') as file:  # Abre o arquivo para leitura aceitando os acentos e coloca em uma variável.
            reader = csv.DictReader(file)  # Faz a leitura do arquivo.

            for row in reader:  # Para cada linha do arquivo faz a lógica abaixo, separando os parâmetros e criando os atores no DB.
                name = row['name']
                birthday = datetime.strptime(row['birthday'], '%Y-%m-%d').date()
                nationality = row['nationality']

                self.stdout.write(self.style.NOTICE(name))

                Actor.objects.create(
                    name=name,
                    birthday=birthday,
                    nationality=nationality
                )

        self.stdout.write(self.style.SUCCESS('ATORES IMPORTADOS COM SUCESSO!'))
