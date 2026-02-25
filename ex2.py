soma_medias = 0

for i in range(1, 6):
    print(f"\nCadastro do aluno {i}")
    
    nome = input("Digite o nome do aluno: ")
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    
    media = (nota1 + nota2) / 2
    soma_medias = soma_medias + media
    
    print(f"Média do aluno {nome}: {media:.2f}")

    if media > 7:
        print(f"Aluno {nome} APROVADO!")
    else:
        print(f"Aluno {nome} REPROVADO!")

media_turma = soma_medias / 5

print(f"Média geral da turma: {media_turma:.2f}")


#como organizamos o código?
# o código foi organizado baseado nas regras que foram pedidas, 
# primeiramente foi criado uma variável para armazenar a soma das médias dos alunos, 
# depois foi criado um loop para cadastrar os alunos e suas notas, dentro do loop foi calculada a média de cada 
# aluno e verificado se ele foi aprovado ou reprovado, por fim foi calculada a média geral da turma.

