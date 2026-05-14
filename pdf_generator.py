"""
Gerador de PDF para Solicitações de Transporte
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime
import io

def generate_solicitacao_pdf(solicitacao):
    """
    Gera PDF da solicitação de transporte
    
    Args:
        solicitacao: Objeto Solicitacao do banco de dados
        
    Returns:
        bytes: Conteúdo do PDF em bytes
    """
    
    # Criar buffer para o PDF
    buffer = io.BytesIO()
    
    # Criar documento PDF
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    # Estilos
    styles = getSampleStyleSheet()
    
    # Estilo personalizado para título
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=colors.darkblue
    )
    
    # Estilo para subtítulos
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=12,
        spaceAfter=12,
        textColor=colors.darkblue
    )
    
    # Estilo para texto normal
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6
    )
    
    # Lista de elementos do PDF
    story = []
    
    # Cabeçalho
    story.append(Paragraph("SOLICITAÇÃO DE TRANSPORTE", title_style))
    story.append(Paragraph(f"Solicitação nº: {solicitacao.id_solicitacao} - {solicitacao.setor.setor_controle}", subtitle_style))
    story.append(Spacer(1, 10))
    
    # Informações da solicitação
    story.append(Paragraph("INFORMAÇÕES DA SOLICITAÇÃO", subtitle_style))
    
    # Dados da solicitação em tabela
    data = [
        ['Campo', 'Valor'],
        ['Data/Hora', f"{solicitacao.data_embarque.strftime('%d/%m/%Y')} às {solicitacao.hora_embarque.strftime('%H:%M')}"],
        ['Tipo de Transporte', solicitacao.tipo_transporte],
        ['Prioridade', solicitacao.prioridade],
        ['Status', solicitacao.status.title()],
        ['Passageiro', solicitacao.passageiro],
        ['Setor', solicitacao.setor.setor_controle if solicitacao.setor else 'N/A'],
        #['Veículo', solicitacao.veiculo.nome if solicitacao.veiculo else 'N/A'],
        ['Veículo', solicitacao.veiculo.nome + " - " + solicitacao.veiculo.placa if solicitacao.veiculo else 'N/A'],
        #['Placa', solicitacao.veiculo.placa if solicitacao.veiculo else 'N/A'],
        ['Motorista', solicitacao.motorista.nome if solicitacao.motorista else 'N/A'],
        ['Local de Partida', solicitacao.local_partida.nome if solicitacao.local_partida else 'N/A'],
        ['Destino', solicitacao.nome_local_destino_livre if solicitacao.nome_local_destino_livre else (solicitacao.local_destino.nome if solicitacao.local_destino else 'N/A')],
    ]
    
    # Adicionar retorno se disponível
    if solicitacao.hora_retorno:
        data.append(['Hora de Retorno', str(solicitacao.hora_retorno)])
    
    # Adicionar descrição se disponível
    if solicitacao.descricao:
        data.append(['Descrição', solicitacao.descricao])
    
    # Adicionar observações admin se disponível
    if solicitacao.observacoes_admin:
        data.append(['Observações Admin', solicitacao.observacoes_admin])
    
    # Criar tabela
    table = Table(data, colWidths=[4*cm, 8*cm])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
    ]))
    
    story.append(table)
    story.append(Spacer(1, 20))
    
    # Informações de data/hora de geração
    story.append(Paragraph(f"PDF gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}", normal_style))
    
    # Rodapé
    story.append(Spacer(1, 30))
    story.append(Paragraph("Sistema de Gestão de Transporte - EBSERH", 
                          ParagraphStyle('Footer', parent=styles['Normal'], 
                                        fontSize=8, alignment=TA_CENTER, 
                                        textColor=colors.grey)))
    
    # Construir PDF
    doc.build(story)
    
    # Obter bytes do PDF
    pdf_bytes = buffer.getvalue()
    buffer.close()
    
    return pdf_bytes

def generate_multiple_solicitacoes_pdf(solicitacoes):
    """
    Gera PDF com múltiplas solicitações
    
    Args:
        solicitacoes: Lista de objetos Solicitacao
        
    Returns:
        bytes: Conteúdo do PDF em bytes
    """
    
    # Criar buffer para o PDF
    buffer = io.BytesIO()
    
    # Criar documento PDF
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    # Estilos
    styles = getSampleStyleSheet()
    
    # Estilo personalizado para título
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=colors.darkblue
    )
    
    # Estilo para subtítulos
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=12,
        spaceAfter=12,
        textColor=colors.darkblue
    )
    
    # Lista de elementos do PDF
    story = []
    
    # Cabeçalho
    story.append(Paragraph("RELATÓRIO DE SOLICITAÇÕES DE TRANSPORTE", title_style))
    story.append(Paragraph(f"Total de solicitações: {len(solicitacoes)}", subtitle_style))
    story.append(Spacer(1, 20))
    
    # Para cada solicitação
    for i, sol in enumerate(solicitacoes, 1):
        story.append(Paragraph(f"Solicitação #{i}: ID {sol.id_solicitacao} - {sol.passageiro}", subtitle_style))
        
        # Dados resumidos
        data = [
            ['Data/Hora', f"{sol.data_embarque.strftime('%d/%m/%Y')} às {sol.hora_embarque.strftime('%H:%M')}"],
            ['Tipo', sol.tipo_transporte],
            ['Status', sol.status.title()],
            ['Prioridade', sol.prioridade],
            ['Setor', sol.setor.setor_controle if sol.setor else 'N/A'],
        ]
        
        # Criar tabela simples
        table = Table(data, colWidths=[3*cm, 6*cm])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        
        story.append(table)
        story.append(Spacer(1, 15))
    
    # Rodapé
    story.append(Spacer(1, 30))
    story.append(Paragraph(f"Relatório gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}", 
                          ParagraphStyle('Footer', parent=styles['Normal'], 
                                        fontSize=8, alignment=TA_CENTER, 
                                        textColor=colors.grey)))
    
    # Construir PDF
    doc.build(story)
    
    # Obter bytes do PDF
    pdf_bytes = buffer.getvalue()
    buffer.close()
    
    return pdf_bytes
