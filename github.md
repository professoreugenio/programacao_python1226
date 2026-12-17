# 1 COMANDOS NO GIT HUB

## CLONAR REPOSITÓRIO
git clone 

## REGISTRAR DADOS USUÁRIO
git config --global user.name "nomeusuario"
git config --global user.name "emailcadastrado"

## CRIAR NOVA BRANCH
git switch -c nomedabranch

## ATUALIZAR REPOSITÓRIO
git add .
git commit -m "nomedaatualização"
git push --set-upstream origin nomedabranch
git push

<!-- obs: este git push --set... somente na primeira vez -->
<!-- depois use só: git push -->
<!--  -->
## SAIR DA BRANCH
git switch main

## JUNTAR A BRANCH À RAIZ DO REPOSITÓRIO(MAIN)
<!-- faça isto na main -->
git merge nomedabranch
git push origin main

## VERIFICANDO CREDENCIAIS NO WINDOWS
No Iniciar do Windows digite "credenciais"
clique em "Gerenciador de credenciais"
