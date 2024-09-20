## É possível reutilizar containers?

R: Sim, é possível reutilizar um container com o comando `docker start`.

Abaixo mostro um exemplo de como é possível reutilizar um container.

![Exemplo de reutilização de container](https://github.com/user-attachments/assets/645d3f9e-6a62-4ba3-9d10-506fb27cd520)

Inicialmente verifico os logs do container da **etapa 01** e é possível ver que ele foi executado 2x, depois 
utilizei o comando `docker start <nome ou id do container>` para reutilizar o container que foi criado na etapa 01 e estava parado.
Por fim executo os logs novamente e é possível concluir que o container foi executado mais uma vez.
