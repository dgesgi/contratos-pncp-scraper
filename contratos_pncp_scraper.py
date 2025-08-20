import httpx
import pandas as pd

data = {
    'nome_unidade': [],
    'municipio_nome': [],
    'uf_sigla': [],
    'uf_nome': [],
    'razao_social': [],
    'esfera': [],
    'poder': [],
    'cnpj': [],
    'ano_contrato': [],
    'num_contrato': [],
    'data_assinatura': [],
    'data_vigencia_inicio': [],
    'data_vigencia_fim': [],
    'processo': [],
    'nome_razao_social_fornecedor': [],
    'valor_parcela': [],
    'numero_parcelas': [],
    'valor_global': [],
    'objeto_contrato': [],
}

url = 'https://pncp.gov.br/api/pncp/v1/orgaos/00489828000155/contratos/contratacao/2023/110/?pagina={}&tamanhoPagina=10'

for n in range(1, 100):
    r = httpx.get(url.format(n))
    if r.status_code != 200:
        break
    else:
        contratos = r.json()['data']
        print(f'Página {n}: {len(contratos)} contratos')
        for contrato in contratos:
            data['nome_unidade'].append(contrato['unidadeOrgao']['nomeUnidade'])
            data['municipio_nome'].append(contrato['unidadeOrgao']['municipioNome'])
            data['uf_sigla'].append(contrato['unidadeOrgao']['ufSigla'])
            data['uf_nome'].append(contrato['unidadeOrgao']['ufNome'])
            data['razao_social'].append(contrato['orgaoEntidade']['razaoSocial'])
            data['esfera'].append(contrato['orgaoEntidade']['esferaId'])
            data['poder'].append(contrato['orgaoEntidade']['poderId'])
            data['cnpj'].append(contrato['niFornecedor'])
            data['ano_contrato'].append(contrato['anoContrato'])
            data['num_contrato'].append(contrato['sequencialContrato'])
            data['data_assinatura'].append(contrato['dataAssinatura'])
            data['data_vigencia_inicio'].append(contrato['dataVigenciaInicio'])
            data['data_vigencia_fim'].append(contrato['dataVigenciaFim'])
            data['processo'].append(contrato['processo'])
            data['nome_razao_social_fornecedor'].append(contrato['nomeRazaoSocialFornecedor'])
            data['valor_parcela'].append(contrato['valorParcela'])
            data['numero_parcelas'].append(contrato['numeroParcelas'])
            data['valor_global'].append(contrato['valorGlobal'])
            data['objeto_contrato'].append(contrato['objetoContrato'])

df = pd.DataFrame(data)
output_path = 'contratos.xlsx'
df.to_excel(output_path, index=False)
print(f'Contratos salvos em {output_path}')