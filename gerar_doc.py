import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_doc():
    doc = docx.Document()
    
    # Title
    title = doc.add_heading('Como Funciona o Nosso Fluxo de Caixa (Para Leigos)', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph("Este documento explica de forma simples e direta como o nosso sistema pega os dados complexos do sistema (Viasoft) e os transforma na tela final de Fluxo de Caixa que você vê todos os dias.")
    doc.add_paragraph()
    
    # Section 1
    doc.add_heading('1. A Grande Limpeza (O Fim das Múltiplas Planilhas)', level=1)
    p1 = doc.add_paragraph()
    p1.add_run("Antes: ").bold = True
    p1.add_run("O sistema precisava ler várias planilhas separadas e difíceis de controlar (uma para cartões, outra para cheques, contas a pagar, etc.).\n")
    p1.add_run("Agora: ").bold = True
    p1.add_run("Nós jogamos tudo isso fora! Passamos a usar uma estrutura profissional chamada 'Modelo Estrela'. Isso significa que o nosso banco de dados agora só cospe listas puras de dados em duas categorias: ")
    p1.add_run("O Diário do Dinheiro (Tabelas Fato)").bold = True
    p1.add_run(" e os ")
    p1.add_run("Tradutores (Tabelas Dimensão)").bold = True
    p1.add_run(".\n\n")

    # Section 2
    doc.add_heading('2. O Diário do Dinheiro (Tabelas FATO)', level=1)
    p2 = doc.add_paragraph("Nós extraímos do sistema 3 listas cruas, que anotam cada centavo que se move na empresa:\n")
    p2.add_run("➔ Fato 1 (O que já Recebemos): ").bold = True
    p2.add_run("Tudo o que já entrou na nossa conta bancária no passado.\n")
    p2.add_run("➔ Fato 2 (O que já Pagamos): ").bold = True
    p2.add_run("Tudo o que já pagamos a fornecedores e despesas (esses valores são transformados em negativos matematicamente).\n")
    p2.add_run("➔ Fato 3 (A Bola de Cristal - Projetado): ").bold = True
    p2.add_run("Todos os boletos e compromissos que ainda vão vencer no futuro (o que ainda está em aberto/não pago).")
    
    # Section 3
    doc.add_heading('3. Os Tradutores (Tabelas DIMENSÃO)', level=1)
    p3 = doc.add_paragraph("O grande problema do 'Diário do Dinheiro' é que os sistemas de computador só gravam códigos numéricos (ex: Categoria 41, Banco 9). Para o painel ficar legível para humanos, usamos três dicionários:\n")
    p3.add_run("➔ Tradutor de Pessoas: ").bold = True
    p3.add_run("Transforma o código na Razão Social do cliente ou fornecedor.\n")
    p3.add_run("➔ Tradutor de Portadores (Bancos/Formas de Pagamento): ").bold = True
    p3.add_run("Descobre se aquele dinheiro está no Banco Sicoob, na Caixa Geral, ou se foi no Cartão.\n")
    p3.add_run("➔ Tradutor de Categorias (Plano de Contas): ").bold = True
    p3.add_run("Descobre se a despesa foi uma Manutenção de Veículo, Pagamento de Internet, etc.\n")

    # Section 4
    doc.add_heading('4. A Regra de Ouro (Entradas vs Saídas)', level=1)
    p4 = doc.add_paragraph("Durante a montagem, percebemos que a forma de enxergar o dinheiro mudava dependendo se ele estava entrando ou saindo. Por isso, criamos uma regra inteligente no robô:\n")
    p4.add_run("🟢 Quando o dinheiro ENTRA: ").bold = True
    p4.add_run("A coisa mais importante é saber 'Por onde ele entrou?'. Então, agrupamos as receitas usando o nome do nosso Banco/Caixa (Ex: Banco do Brasil, Cheques, Safrapay).\n")
    p4.add_run("🔴 Quando o dinheiro SAI: ").bold = True
    p4.add_run("A coisa mais importante é saber 'No que gastamos?'. Então, agrupamos as saídas usando o Plano de Contas (Ex: Fornecedores, Despesas com Transporte, Comissões).")

    # Section 5
    doc.add_heading('5. A Matriz Final (O Resultado)', level=1)
    p5 = doc.add_paragraph()
    p5.add_run("Todos os dias, o robô pega essas 3 listas do Diário, cruza com os 3 Tradutores, aplica a Regra de Ouro, e cospe tudo no arquivo ").italic = True
    p5.add_run("matriz_fluxo.html").bold = True
    p5.add_run(".\n\nLá, a mágica do visual acontece: o painel coloca as datas lado a lado e subtrai automaticamente as despesas das receitas, criando uma linha contínua do tempo onde o Passado e o Futuro se encontram no mesmo painel.\n\nIsso permite que você veja não apenas o saldo de hoje, mas preveja perfeitamente o saldo de todos os dias da próxima semana!")
    
    doc.save('Explicacao_Fluxo_de_Dados.docx')
    print("Documento Word criado com sucesso.")

if __name__ == '__main__':
    create_doc()
