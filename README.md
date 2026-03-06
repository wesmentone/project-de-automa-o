<h1>🤖 Automação de Cadastro de Produtos com Python</h1>

<p>
Projeto de automação desenvolvido em <b>Python</b> utilizando a biblioteca <b>PyAutoGUI</b> para realizar o cadastro automático de produtos em um sistema web.
</p>

<p>
A automação acessa uma página de login, realiza a autenticação no sistema e cadastra produtos automaticamente a partir de uma planilha de dados.
</p>

<hr>

<h2>🎯 Objetivo do Projeto</h2>

<p>
O objetivo deste projeto é demonstrar como a automação pode ser utilizada para eliminar tarefas repetitivas e aumentar a produtividade em processos operacionais.
</p>

<p>
A solução simula a interação humana com o computador, controlando mouse e teclado para preencher formulários automaticamente com dados extraídos de uma base estruturada.
</p>

<p>
Este projeto também serve como prática de conceitos importantes como:
</p>

<ul>
<li>Automação de processos (RPA)</li>
<li>Manipulação de dados com Pandas</li>
<li>Interação com interfaces gráficas utilizando Python</li>
<li>Integração entre dados estruturados e sistemas web</li>
</ul>

<hr>

<h2>⚙️ Tecnologias Utilizadas</h2>

<table border="1">
<tr>
<th>Tecnologia</th>
<th>Função no Projeto</th>
</tr>

<tr>
<td>Python</td>
<td>Linguagem principal utilizada para desenvolver a automação</td>
</tr>

<tr>
<td>PyAutoGUI</td>
<td>Biblioteca responsável por controlar mouse e teclado</td>
</tr>

<tr>
<td>Pandas</td>
<td>Utilizado para leitura e manipulação da planilha de dados</td>
</tr>

<tr>
<td>Time</td>
<td>Utilizado para controlar pausas durante a execução da automação</td>
</tr>

</table>

<hr>

<h2>📂 Estrutura do Projeto</h2>

<pre>
automacao-cadastro-produtos/

│
├── automacao.py
├── produtos.csv
└── README.md
</pre>

<table border="1">
<tr>
<th>Arquivo</th>
<th>Descrição</th>
</tr>

<tr>
<td>automacao.py</td>
<td>Script responsável por executar toda a automação</td>
</tr>

<tr>
<td>produtos.csv</td>
<td>Base de dados contendo os produtos a serem cadastrados</td>
</tr>

<tr>
<td>README.md</td>
<td>Documentação do projeto</td>
</tr>
</table>

<hr>

<h2>📊 Estrutura da Base de Dados</h2>

<p>
Os dados utilizados pela automação são armazenados em uma planilha CSV contendo as informações necessárias para o cadastro de cada produto.
</p>

<table border="1">

<tr>
<th>Coluna</th>
<th>Descrição</th>
</tr>

<tr>
<td>codigo</td>
<td>Código único de identificação do produto</td>
</tr>

<tr>
<td>marca</td>
<td>Marca ou fabricante do produto</td>
</tr>

<tr>
<td>tipo</td>
<td>Categoria ou tipo do produto</td>
</tr>

<tr>
<td>categoria</td>
<td>Segmento ao qual o produto pertence</td>
</tr>

<tr>
<td>preco_unitario</td>
<td>Preço unitário do produto</td>
</tr>

<tr>
<td>custo</td>
<td>Custo de aquisição ou produção</td>
</tr>

<tr>
<td>obs</td>
<td>Campo opcional para observações adicionais</td>
</tr>

</table>

<hr>

<h2>🔄 Fluxo Completo da Automação</h2>

<p>
A automação segue uma sequência lógica de etapas que simulam a interação de um usuário real com o sistema.
</p>

<h3>1️⃣ Inicialização do Script</h3>

<ul>
<li>Importação das bibliotecas necessárias</li>
<li>Definição de pausas automáticas entre as ações</li>
<li>Carregamento da planilha de dados utilizando Pandas</li>
</ul>

<h3>2️⃣ Abertura do Navegador</h3>

<ul>
<li>A automação pressiona a tecla Windows</li>
<li>Pesquisa pelo navegador Edge</li>
<li>Abre o navegador</li>
<li>Insere o link do sistema no navegador</li>
</ul>

<h3>3️⃣ Login no Sistema</h3>

<ul>
<li>Localiza o campo de e-mail</li>
<li>Preenche com o usuário</li>
<li>Localiza o campo de senha</li>
<li>Preenche com a senha</li>
<li>Clica no botão de login</li>
</ul>

<h3>4️⃣ Acesso à Área de Cadastro</h3>

<ul>
<li>Navega até o menu de cadastro de produtos</li>
<li>Acessa o formulário de inserção de novos produtos</li>
</ul>

<h3>5️⃣ Leitura dos Dados da Planilha</h3>

<ul>
<li>O Pandas percorre cada linha da planilha</li>
<li>Cada linha representa um produto a ser cadastrado</li>
</ul>

<h3>6️⃣ Preenchimento Automático dos Campos</h3>

<p>Para cada produto, a automação:</p>

<ul>
<li>Preenche o campo código</li>
<li>Preenche a marca</li>
<li>Define o tipo</li>
<li>Seleciona a categoria</li>
<li>Insere o preço unitário</li>
<li>Insere o custo</li>
<li>Adiciona observações se existirem</li>
</ul>

<h3>7️⃣ Envio do Cadastro</h3>

<ul>
<li>Clica no botão de envio</li>
<li>Aguarda o carregamento do sistema</li>
<li>Reinicia o processo para o próximo produto</li>
</ul>

<p>
Esse ciclo continua até que todos os produtos da planilha sejam cadastrados.
</p>

<hr>

<h2>▶️ Como Executar o Projeto</h2>

<h3>1️⃣ Instalar as dependências</h3>

<pre>
pip install pyautogui
pip install pandas
</pre>

<h3>2️⃣ Executar o script</h3>

<pre>
python automacao.py
</pre>

<hr>

<h2>⚠️ Observações Importantes</h2>

<ul>
<li>Durante a execução da automação, evite movimentar o mouse ou teclado</li>
<li>O tempo de carregamento das páginas pode variar dependendo da conexão e da velocidade da sua máquina</li>
<li>Certifique-se de que a estrutura da planilha esteja correta</li>
</ul>

<hr>

<h2>🚀 Possíveis Melhorias</h2>

<ul>
<li>Integração com Selenium para automação web mais robusta</li>
<li>Criação de interface gráfica para controle da automação</li>
<li>Validação automática dos dados antes do cadastro</li>
<li>Logs de execução para auditoria do processo</li>
</ul>

<hr>



<h2>📌 Conclusão</h2>

<p>
Este projeto demonstra como a automação pode transformar tarefas repetitivas em processos eficientes e escaláveis, utilizando ferramentas simples do ecossistema Python.
</p>

<p>
Além de servir como prática técnica, o projeto evidencia o potencial da automação para aplicações reais em ambientes corporativos.
</p>
