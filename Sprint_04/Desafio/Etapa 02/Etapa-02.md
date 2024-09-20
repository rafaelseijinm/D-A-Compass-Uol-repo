## É possível reutilizar containers?

R: Sim, é possível reutilizar um container com o comando `docker start`.

Abaixo mostro um exemplo de como é possível reutilizar um container.

![Exemplo de reutilização de container](https://github.com/user-attachments/assets/645d3f9e-6a62-4ba3-9d10-506fb27cd520)

Para verificarmos quais os containers parados disponíveis, utilizamos o comando `docker ps -a`, depois 
é só utilizar o comando `docker start <nome ou id do container>` para usar um container que já tinha 
sido criado antes mas não estava sendo usado.
