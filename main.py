"""
Estudante: Miguel Santana Luqui
Curso: Superior de Tecnologia em Análise de Desenvolvimento de Sistemas
Disciplina: Raciocínio Computacional
Professor-Tutor: Wellington R Monteiro
"""

import pickle


def load_dict(file_name):
    # Função de carregar as listas dentro dos arquivos bin.
    try:
        with open(file_name, "rb") as f:
            return pickle.load(f)

    # Caso não existir uma estudantes ou arquivo, um novo dicionário será criado.
    except FileNotFoundError:
        return {}


class Pessoa:
    # Base para outras classes (Estudantes/Professores)

    def __init__(self, codigo, nome, cpf):
        self.Codigo = codigo
        self.Nome = nome
        self.Cpf = cpf

    def print(self):
        # Função de printar cada pessoa.
        print(f"Código: {self.Codigo} | "
              f"Nome: {self.Nome} | "
              f"CPF: {self.Cpf}")

    @staticmethod
    def add(pessoa, lista, file_name):
        # Função de adicionar uma pessoa.
        while True:
            codigo = input_function_codigo("código do cadastro a ser adicionado")
            if codigo is None:
                break

            # Verificando se o código já existe na lista.
            elif codigo in lista:
                print(f"ERROR: O código digitado já está cadastrado! Tente Novamente.")

            else:
                nome = input(f"Digite o nome do {pessoa}: ")
                cpf = input(f"Digite o CPF do {pessoa}: ")
                dados = Pessoa(codigo, nome, cpf)
                lista[codigo] = dados
                save_dict(file_name, lista)
                print(f"\"{lista[codigo].Nome}\" foi cadastrado(a) com sucesso.")
                break

    @staticmethod
    def listar(pessoas, lista):
        print(f"\n\n===> LISTA DE {pessoas.upper()} <===")
        # Apresentação da estudantes organizada de pessoas (estudantes ou professores).
        if not lista:
            print(f"Não há {pessoas} cadastrados.")
        # Para cada pesssoa cadastrada na lista, apresentar o código, e os dados da pessoa.
        for dados in lista.values():
            dados.print()


class Estudante(Pessoa):
    # Classe de estudantes (que herda a classe "Pessoa")
    titulo = "estudantes"
    file_name = "estudantes.bin"
    estudantes = {}

    @staticmethod
    def listar(par=None, par2=None):
        # Função de listar estudantes (descarta parâmetros e chama a função da classe "Pessoa").
        Pessoa.listar("estudantes", Estudante.estudantes)

    @staticmethod
    def add(par=None, par2=None, par3=None):
        # Função de adicionar (descarta parâmetros e chama a função da classe "Pessoa").
        Pessoa.add("estudante", Estudante.estudantes, Estudante.file_name)

    @staticmethod
    def edit():
        # Função de editar estudantes.
        while True:
            codigo = input_function_codigo("código do cadastro a ser editado")

            if codigo is None:
                break

            # Verificando se o código realmente existe na estudantes.
            elif codigo in Estudante.estudantes:
                print(f"Você está editando o cadastro de "
                      f"\"{Estudante.estudantes[codigo].Nome}\" com o código: {codigo}")

                dados = Estudante.estudantes[codigo]
                while True:
                    novo_codigo = input_function_codigo("novo código")
                    if novo_codigo is None:
                        break

                    # Se o novo código for diferente após edição, o programa apaga e cria um novo cadastro.
                    elif novo_codigo in Estudante.estudantes and novo_codigo != codigo:
                        print(f"ERROR: O código \"{novo_codigo}\" já está sendo utilizado por outro estudante!")
                        continue

                    elif novo_codigo != codigo:
                        dados.Codigo = novo_codigo
                        Estudante.estudantes.pop(codigo)
                        # Editando as matriculas do estudante para o novo cadastro.
                        if codigo in Matricula.matriculas:
                            Matricula.matriculas[novo_codigo] = Matricula.matriculas[codigo]
                            Matricula.matriculas.pop(codigo)
                            Matricula.save()
                        Estudante.estudantes[novo_codigo] = dados

                    nome = input(f"Digite o novo nome do estudante: ")
                    cpf = input(f"Digite o novo CPF do estudante: ")

                    dados.Nome = nome
                    dados.Cpf = cpf
                    save_dict(Estudante.file_name, Estudante.estudantes)
                    print(f"O cadastro do estudante \"{Estudante.estudantes[novo_codigo].Nome}\" "
                          f"foi alterado com sucesso.")
                    break
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")

    @staticmethod
    def delete():
        # Função de deletar o cadastro completo de estudantes.
        while True:
            codigo = input_function_codigo("código do cadastro a ser deletado")

            if codigo is None:
                break

            # Verificando se o cadastro realmente existe na estudantes, para depois apagá-lo.
            elif codigo in Estudante.estudantes:
                print(f"\nVocê está prestes a deletar o cadastro de \"{Estudante.estudantes[codigo].Nome}\"...")
                if not confirmation():
                    break

                nome = Estudante.estudantes[codigo].Nome

                Estudante.estudantes.pop(codigo)
                # Apagando as matrículas do estudante.
                if codigo in Matricula.matriculas:
                    Matricula.matriculas.pop(codigo)
                    Matricula.save()
                save_dict(Estudante.file_name, Estudante.estudantes)
                print(f"Você deletou o cadastro de "
                      f"\"{nome}\" utilizando o código: {codigo} com sucesso.")
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")


class Professor(Pessoa):
    # Classe de professores (que também herda a classe "Pessoa")
    titulo = "professores"
    file_name = "professores.bin"
    professores = {}

    @staticmethod
    def listar(par1=None, par2=None):
        # Função de listar professores (descarta parâmetros e chama a função da classe "Pessoa").
        Pessoa.listar("professores", Professor.professores)

    @staticmethod
    def add(par=None, par2=None, par3=None):
        # Função de adicionar professores (descarta parâmetros e chama a função da classe "Pessoa").
        Pessoa.add("professor", Professor.professores, Professor.file_name)

    @staticmethod
    def edit():
        # Função de editar professores.
        while True:
            codigo = input_function_codigo("código do cadastro a ser editado")

            if codigo is None:
                break

            # Verificando se o código realmente existe na estudantes.
            elif codigo in Professor.professores:
                print(f"Você está editando o cadastro de "
                      f"\"{Professor.professores[codigo].Nome}\" com o código: {codigo}")

                dados = Professor.professores[codigo]
                while True:
                    novo_codigo = input_function_codigo("novo código")
                    if novo_codigo is None:
                        break

                    # Se o novo código for diferente após edição, o programa apaga e cria um novo cadastro.
                    elif novo_codigo in Professor.professores and novo_codigo != codigo:
                        print(f"ERROR: O código \"{novo_codigo}\" já está sendo utilizado por outro professores(a)!")
                        continue

                    elif novo_codigo != codigo:
                        dados.Codigo = novo_codigo
                        Professor.professores.pop(codigo)
                        # Registrando o novo cadastro do professor nas turmas.
                        items = [item for item in Turma.turmas.values() if item.Codigo_Professor == codigo]
                        for item in items:
                            item.Codigo_Professor = novo_codigo
                        if items:
                            Turma.save()
                        Professor.professores[novo_codigo] = dados

                    nome = input(f"Digite o novo nome do professores(a): ")
                    cpf = input(f"Digite o novo CPF do professores(a): ")

                    dados.Nome = nome
                    dados.Cpf = cpf
                    save_dict(Professor.file_name, Professor.professores)
                    print(f"O cadastro do professores(a) \"{Professor.professores[novo_codigo].Nome}\" "
                          f"foi alterado com sucesso.")
                    break
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")

    @staticmethod
    def delete():
        # Função de deletar o cadastro completo de professores.
        while True:
            codigo = input_function_codigo("código do cadastro a ser deletado")

            if codigo is None:
                break

            # Verificando se o cadastro realmente existe na lista, para depois apagá-lo.
            elif codigo in Professor.professores:
                print(f"\nVocê está prestes a deletar o cadastro de \"{Professor.professores[codigo].Nome}\"...")
                if not confirmation():
                    break

                nome = Professor.professores[codigo].Nome

                Professor.professores.pop(codigo)
                # Removendo o professor da turma, deixando a turma "Sem Professor".
                items = [item for item in Turma.turmas.values() if item.Codigo_Professor == codigo]
                for item in items:
                    item.Codigo_Professor = None
                if items:
                    Turma.save()

                save_dict(Professor.file_name, Professor.professores)
                print(f"Você deletou o cadastro de "
                      f"\"{nome}\" utilizando o código: {codigo} com sucesso.")
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")


class Disciplina:
    # Classe das disciplinas.
    titulo = "disciplinas"
    file_name = "disciplinas.bin"
    disciplinas = {}

    def __init__(self, codigo, nome):
        self.Codigo = codigo
        self.Nome = nome

    def print(self):
        print(f"Código: {self.Codigo} | "
              f"Nome: {self.Nome}")

    @staticmethod
    def add():
        # Função de adicionar disciplinas.
        while True:
            codigo = input_function_codigo("código do cadastro a ser adicionado")
            if codigo is None:
                break

            # Verificando se o código já existe na lista.
            elif codigo in Disciplina.disciplinas:
                print(f"ERROR: O código digitado já está cadastrado! Tente Novamente.")

            else:
                nome = input(f"Digite o nome da disciplina: ")
                dados = Disciplina(codigo, nome)
                Disciplina.disciplinas[codigo] = dados
                save_dict(Disciplina.file_name, Disciplina.disciplinas)
                print(f"\"{Disciplina.disciplinas[codigo].Nome}\" foi cadastrado(a) com sucesso.")
                break

    @staticmethod
    def edit():
        # Função de editar disciplinas.
        while True:
            codigo = input_function_codigo("código do cadastro a ser editado")

            if codigo is None:
                break

            # Verificando se o código realmente existe na lista.
            elif codigo in Disciplina.disciplinas:
                print(f"Você está editando o cadastro da disciplina "
                      f"\"{Disciplina.disciplinas[codigo].Nome}\" com o código: {codigo}")

                dados = Disciplina.disciplinas[codigo]
                while True:
                    novo_codigo = input_function_codigo("novo código")
                    if novo_codigo is None:
                        break

                    # Se o novo código for diferente após edição, o programa apaga e cria um novo cadastro.
                    elif novo_codigo in Disciplina.disciplinas and novo_codigo != codigo:
                        print(f"ERROR: O código \"{novo_codigo}\" já está sendo utilizado por outra disciplina!")
                        continue

                    elif novo_codigo != codigo:
                        dados.Codigo = novo_codigo
                        Disciplina.disciplinas.pop(codigo)
                        # Registrando o novo cadastro da disciplina nas turmas.
                        items = [item for item in Turma.turmas.values() if item.Codigo_Disciplina == codigo]
                        for item in items:
                            item.Codigo_Disciplina = novo_codigo
                        if items:
                            Turma.save()
                        Disciplina.disciplinas[novo_codigo] = dados

                    nome = input(f"Digite o novo nome do disciplina: ")

                    dados.Nome = nome
                    save_dict(Disciplina.file_name, Disciplina.disciplinas)
                    print(f"O cadastro da disciplina \"{Disciplina.disciplinas[novo_codigo].Nome}\" "
                          f"foi alterado com sucesso.")
                    break
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")

    @staticmethod
    def delete():
        # Função de deletar disciplinas.
        while True:
            codigo = input_function_codigo("código do cadastro a ser deletado")

            if codigo is None:
                break

            # Verificando se o cadastro realmente existe na lista, para depois apagá-lo.
            elif codigo in Disciplina.disciplinas:
                print(f"\nVocê está prestes a deletar o "
                      f"cadastro da disciplina \"{Disciplina.disciplinas[codigo].Nome}\"...")
                if not confirmation():
                    break

                print(f"Você deletou o cadastro da disciplina "
                      f"\"{Disciplina.disciplinas[codigo].Nome}\" utilizando o código: {codigo} com sucesso.")
                Disciplina.disciplinas.pop(codigo)
                # Removendo a disciplina da turma, deixando a turma "Sem Disciplina".
                items = [item for item in Turma.turmas.values() if item.Codigo_Disciplina == codigo]
                for item in items:
                    item.Codigo_Disciplina = None
                if items:
                    Turma.save()
                save_dict(Disciplina.file_name, Disciplina.disciplinas)
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")

    @staticmethod
    def listar():
        # Função de listar as disciplinas.
        print(f"\n\n===> LISTA DE DISCIPLINAS <===")
        # Apresentação da estudantes organizada de disciplinas.
        if not Disciplina.disciplinas:
            print(f"Não há disciplinas cadastradas.")
        # Para cada disciplina cadastrada na estudantes, apresentar o código, e o nome da disciplina.
        for dados in Disciplina.disciplinas.values():
            dados.print()


class Turma:
    # Classe das turmas.
    titulo = "turmas"
    file_name = "turmas.bin"
    turmas = {}

    def __init__(self, codigo_turma, professor, disciplina):
        self.Codigo = codigo_turma
        self.Codigo_Professor = professor
        self.Codigo_Disciplina = disciplina

    def print(self):
        # Função de printar os dados de cada turma.
        stringbuilder = f"Código da Turma: {self.Codigo} | "

        # Verificando se existe um professor nessa turma.
        if self.Codigo_Professor:
            stringbuilder += (f"Professor: {self.Codigo_Professor} - "
                              f"{Professor.professores[self.Codigo_Professor].Nome} | ")
        else:
            stringbuilder += "*SEM PROFESSOR* | "

        # Verificando se existe uma disciplina nessa turma.
        if self.Codigo_Disciplina:
            stringbuilder += (f"Disciplina: {self.Codigo_Disciplina} - "
                              f"{Disciplina.disciplinas[self.Codigo_Disciplina].Nome}")
        else:
            stringbuilder += "*SEM DISCIPLINA*"

        print(stringbuilder)

    @staticmethod
    def save():
        # Função de salvar os dados da turma (usada em outras classes).
        save_dict(Turma.file_name, Turma.turmas)

    @staticmethod
    def add():
        # Função de adicionar uma nova turma.
        while True:
            codigo = input_function_codigo(f"código da turma a ser adicionada")
            if codigo is None:
                break

            # Verificando se o código já existe na lista.
            elif codigo in Turma.turmas:
                print(f"ERROR: O código digitado já está cadastrado! Tente Novamente.")

            else:
                while True:
                    codigo_professor = input_function_codigo("código do professor da turma")
                    if codigo_professor is None:
                        break

                    # Se o novo código for diferente após edição, o programa apaga e cria um novo cadastro.
                    elif codigo_professor not in Professor.professores:
                        print(f"ERROR: O código \"{codigo_professor}\" não existe na lista "
                              f"de professores! Tente novamente.")
                        continue
                    break

                if codigo_professor is None:
                    break

                while True:
                    codigo_disciplina = input_function_codigo("código da disciplina da turma")
                    if codigo_disciplina is None:
                        break

                    elif codigo_disciplina not in Disciplina.disciplinas:
                        print(f"ERROR: O código \"{codigo_disciplina}\" não existe na lista "
                              f"de disciplinas! Tente novamente.")
                        continue
                    break

                if codigo_disciplina is None:
                    break

                dados = Turma(codigo, codigo_professor, codigo_disciplina)
                Turma.turmas[codigo] = dados
                save_dict(Turma.file_name, Turma.turmas)
                print(f"A turma de código \"{codigo}\" foi cadastrado(a) com sucesso.")
                break

    @staticmethod
    def edit():
        # Função de editar uma turma.
        while True:
            codigo = input_function_codigo(f"código da turma a ser editada")

            if codigo is None:
                break

            # Verificando se o código realmente existe na lista.
            elif codigo in Turma.turmas:
                print(f"Você está editando o cadastro da turma de código \"{codigo}\"")

                dados = Turma.turmas[codigo]
                while True:
                    novo_codigo = input_function_codigo("novo código")
                    if novo_codigo is None:
                        break

                    # Se o novo código já estiver em uso, o programa pede outro código.
                    elif novo_codigo in Turma.turmas and novo_codigo != codigo:
                        print(f"ERROR: O código \"{novo_codigo}\" já está sendo utilizado por outra turma!")
                        continue

                    elif novo_codigo != codigo:
                        dados.Codigo = novo_codigo
                        Turma.turmas.pop(codigo)
                        # Atualizando a turma nas matrículas feitas nela.
                        items = [item for item in Matricula.matriculas.values() if codigo in item.Codigo_Turmas]
                        for item in items:
                            item.Codigo_Turmas.remove(codigo)
                            item.Codigo_Turmas.append(novo_codigo)

                        if items:
                            Matricula.save()
                        Turma.turmas[novo_codigo] = dados

                    while True:
                        codigo_professor = input_function_codigo("código do professor da turma")
                        if codigo_professor is None:
                            break

                        elif codigo_professor not in Professor.professores:
                            print(f"ERROR: O código \"{codigo_professor}\" não existe na lista "
                                  f"de professores! Tente novamente.")
                            continue
                        break

                    if codigo_professor is None:
                        break

                    while True:
                        codigo_disciplina = input_function_codigo("código da disciplina da turma")
                        if codigo_disciplina is None:
                            break

                        elif codigo_disciplina not in Disciplina.disciplinas:
                            print(f"ERROR: O código \"{codigo_disciplina}\" não existe na lista "
                                  f"de disciplinas! Tente novamente.")
                            continue
                        break

                    if codigo_disciplina is None:
                        break

                    dados.Codigo_Professor = codigo_professor
                    dados.Codigo_Disciplina = codigo_disciplina

                    save_dict(Turma.file_name, Turma.turmas)
                    print(f"O cadastro da turma de código \"{novo_codigo}\" "
                          f"foi alterado com sucesso.")
                    break
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")

    @staticmethod
    def delete():
        # Função de deletar o cadastro completo de uma turma.
        while True:
            codigo = input_function_codigo("código do cadastro a ser deletado")

            if codigo is None:
                break

            # Verificando se o cadastro realmente existe na lista, para depois apagá-lo.
            elif codigo in Turma.turmas:
                print(f"\nVocê está prestes a deletar o cadastro da turma de código \"{codigo}\"...")
                if not confirmation():
                    break

                print(f"Você deletou o cadastro da turma de código \"{codigo}\" com sucesso.")
                Turma.turmas.pop(codigo)
                # Deletando todas as matrículas feitas nessa turma.
                items = [item for item in Matricula.matriculas.values() if codigo in item.Codigo_Turmas]
                for item in items:
                    item.Codigo_Turmas.remove(codigo)
                    if not item.Codigo_Turmas:
                        Matricula.matriculas.pop(item.Codigo)

                if items:
                    Matricula.save()
                save_dict(Turma.file_name, Turma.turmas)
                break

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")

    @staticmethod
    def listar():
        # Função de listar as turmas.
        print(f"\n\n===> LISTA DE {Turma.titulo.upper()} <===")
        if not Turma.turmas:
            print(f"Não há {Turma.titulo} cadastradas.")
        # Para cada turma cadastrada na lista, apresentar o código, professores, e disciplina da turma.
        for dados in Turma.turmas.values():
            dados.print()


class Matricula:
    # Classe das matrículas.
    titulo = "matriculas"
    file_name = "matriculas.bin"
    matriculas = {}

    def __init__(self, estudante):
        self.Codigo = estudante
        self.Codigo_Turmas = []

    def print(self):
        # Função de printar os dados de cada matrícula.
        print(f"Estudante: {self.Codigo} - {Estudante.estudantes[self.Codigo].Nome}")
        for turma in self.Codigo_Turmas:
            Turma.turmas[turma].print()
        print()

    @staticmethod
    def save():
        # Função de salvar a matrícula (usada em outras classes).
        save_dict(Matricula.file_name, Matricula.matriculas)

    @staticmethod
    def add(codigo=None):
        # Função de adicionar uma nova matrícula (parâmetro "código" usado na função de editar uma matrícula).
        while True:
            if codigo is None:
                codigo_estudante = input_function_codigo(f"código do estudante")

            else:
                codigo_estudante = codigo

            if codigo_estudante is None:
                break

            # Verificando se o estudante existe.
            elif codigo_estudante not in Estudante.estudantes:
                print(f"ERROR: O código \"{codigo_estudante}\" não existe na lista "
                      f"de estudantes! Tente novamente.")
                continue
            break

        if codigo_estudante is None:
            return

        elif codigo_estudante in Matricula.matriculas:
            dados = Matricula.matriculas[codigo_estudante]

        else:
            dados = Matricula(codigo_estudante)
            Matricula.matriculas[codigo_estudante] = dados

        while True:
            codigo_turma = input_function_codigo("código da turma")
            if codigo_turma is None:
                break

            elif codigo_turma not in Turma.turmas:
                print(f"ERROR: O código \"{codigo_turma}\" não existe na lista "
                      f"de turmas! Tente novamente.")
                continue

            elif dados is not None and codigo_turma in dados.Codigo_Turmas:
                print(f"ERROR: O estudante já está cadastrado na turma de código \"{codigo_turma}\"! Tente novamente.")
                continue
            break

        if codigo_turma is None:
            return

        dados.Codigo_Turmas.append(codigo_turma)

        Matricula.save()
        print(f"A matrícula de \"{Estudante.estudantes[codigo_estudante].Nome} - "
              f"Turma: {codigo_turma}\" foi cadastrado(a) com sucesso.")

    @staticmethod
    def edit():
        # Função de editar uma matrícula (deleta a matrícula e faz uma nova).
        Matricula.add(Matricula.delete())

    @staticmethod
    def delete():
        # Função de deletar uma matrícula.
        while True:
            codigo = input_function_codigo("código do estudante a ser desmatriculado")

            if codigo is None:
                break

            # Verificando se o cadastro realmente existe na lista, para depois apagá-lo.
            elif codigo in Matricula.matriculas:
                dados = Matricula.matriculas[codigo]
                codigo_turma = Matricula.input_codigo_turma(dados)

                if codigo_turma is None or not confirmation():
                    return

                print(f"Você deletou a matrícula de "
                      f"\"{Estudante.estudantes[codigo].Nome}\" - \"{codigo_turma}\" com sucesso.")

                dados.Codigo_Turmas.remove(codigo_turma)

                if not dados.Codigo_Turmas:
                    Matricula.matriculas.pop(codigo)

                Matricula.save()
                return codigo

            else:
                print("ERROR: O código digitado não está cadastrado! Tente Novamente.")

    @staticmethod
    def input_codigo_turma(dados):
        while True:
            codigo_turma = input_function_codigo("código da turma")
            if codigo_turma is None:
                break

            elif dados is not None and codigo_turma not in dados.Codigo_Turmas:
                print(
                    f"ERROR: O estudante não está cadastrado na turma de código "
                    f"\"{codigo_turma}\"! Tente novamente.")
                continue
            break
        return codigo_turma

    @staticmethod
    def listar():
        # Função de listar as matrículas.
        print(f"\n\n===> LISTA DE MATRÍCULAS <===")
        if not Matricula.matriculas:
            print(f"Não há matrículas cadastradas.")
        # Para cada matrícula na estudantes, apresentar o código, e dados do aluno e da turma da matrícula.
        for dados in Matricula.matriculas.values():
            dados.print()


# Lista de arquivos e seus respectivos dicionários.
Estudante.estudantes = load_dict("estudantes.bin")
Professor.professores = load_dict("professores.bin")
Disciplina.disciplinas = load_dict("disciplinas.bin")
Turma.turmas = load_dict("turmas.bin")
Matricula.matriculas = load_dict("matriculas.bin")


def save_dict(file_name, lista):
    # Função de sobreescrever as alterações nas listas dentro dos arquivos bin.
    with open(file_name, "wb") as f:
        pickle.dump(lista, f)


def menu_principal():
    # Tela do menu principal.
    print("===> MENU PRINCIPAL <===\n"
          "\n(1) Estudantes"
          "\n(2) Professores"
          "\n(3) Disciplinas"
          "\n(4) Turmas"
          "\n(5) Matrículas"
          "\n\n(0) SAIR\n")


def input_function_int(minimo=0, maximo=1):
    while True:
        # Seleção de opção do usuário
        opcao_string = input("Digite uma opção válida: ")
        opcao = int(opcao_string) if opcao_string.isdecimal() else -1
        if minimo <= opcao <= maximo:
            return opcao

        print("ERROR: Você selecionou uma opção *inválida*! Tente Novamente.")


def input_function_codigo(operation):
    # Função de input de usuário (int) ou cancelar a operação.
    while True:
        codigo_string = input(
            f"Digite o {operation} *OU* digite *cancel* para voltar: ")

        if codigo_string == "cancel":
            print("Você cancelou a operação.")
            return None

        elif codigo_string.isnumeric():
            return int(codigo_string)
        print("ERROR: O código do estudante deve ser um valor numérico inteiro! Tente Novamente.")


def print_menu_ops(menu_selection):
    # Tela do menu secundário
    print(f"\n===> MENU DE OPERAÇÕES - {menu_selection} <===\n"
          "\n(1) Listar"
          "\n(2) Cadastrar"
          "\n(3) Editar"
          "\n(4) Deletar"
          "\n\n(0) RETORNAR AO MENU PRINCIPAL\n")


def menu_ops(tipo):
    # Tela do menu de operações.
    while True:
        print_menu_ops(tipo.titulo.upper())
        # Seleção de opção secundária do usuário
        selection2 = input_function_int(0, 4)

        # Opção de mostrar a estudantes de pessoas(est/prof).
        if selection2 == 1:
            print(f"Você selecionou a opção secundária válida {selection2}.")
            tipo.listar()

        # Opção de adicionar uma nova pessoa (est/prof) à estudantes.
        elif selection2 == 2:
            print(f"Você selecionou a opção secundária válida {selection2}.")
            tipo.add()

        # Opção de editar um cadastro já existente.
        elif selection2 == 3:
            print(f"Você selecionou a opção secundária válida {selection2}.")
            tipo.edit()

        # Opção de deletar um cadrasto existente.
        elif selection2 == 4:
            print(f"Você selecionou a opção secundária válida {selection2}.")
            tipo.delete()

        # Opção de retornar ao Menu Principal.
        elif selection2 == 0:
            print("Você retornou ao Menu Principal.\n")
            break

        else:
            print("ERROR: Você selecionou uma opção secundária *inválida*! Tente Novamente.")


def confirmation():
    # Função de confirmação.
    while True:
        confirm = input("Tem certeza que deseja prosseguir? y/n\n").lower()

        if confirm == "y":
            return True

        elif confirm == "n":
            print("Você cancelou a operação.")
            return False

        print("ERROR: Você deve confirmar digitando \"y\" ou recusar digitando \"n\"!")


while True:
    menu_principal()
    # Seleção de opção do usuário
    selection = input_function_int(0, 5)

    if selection == 1:
        print(f"Você selecionou a opção válida {selection}.")
        menu_ops(Estudante)

    elif selection == 2:
        print(f"Você selecionou a opção válida {selection}.")
        menu_ops(Professor)

    elif selection == 3:
        print(f"Você selecionou a opção válida {selection}.")
        menu_ops(Disciplina)

    elif selection == 4:
        print(f"Você selecionou a opção válida {selection}.")
        menu_ops(Turma)

    elif selection == 5:
        print(f"Você selecionou a opção válida {selection}.")
        menu_ops(Matricula)

    elif selection == 0:
        # Opção de encerrar o programa.
        print("Encerrando o programa...")
        break

    else:
        print("ERROR: Você selecionou uma opção *inválida*! Tente Novamente.")
