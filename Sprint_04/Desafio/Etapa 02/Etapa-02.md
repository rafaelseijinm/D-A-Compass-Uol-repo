## É possível reutilizar containers?

    R: Sim, é possível reutilizar um container com o comando `docker start`.

    Abaixo mostro um exemplo de como é possível reutilizar um container.

    ![Exemplo de reutilização de container](C:\D&A - CompassUol\Sprint_04\Desafio\Etapa 02\Evidência-02.png)

    Para verificarmos quais os containers parados disponíveis, utilizamos o comando `docker ps -a`, depois é só utilizar o comando `docker start <nome ou id do container>` para usar um container que já tinha sido criado antes mas não estava sendo usado.
