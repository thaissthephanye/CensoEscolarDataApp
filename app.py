import pandas as pd
import json

#tentar ler o arquivo CSV
def main():
    try:
        df = pd.read_csv('microdados_ed_basica_2024.csv', sep=';', encoding='latin1')
        print("Arquivo CSV lido com sucesso.")
    except FileNotFoundError:
        try:
            df = pd.read_csv('microdados_ed_basica_2024.csv', encoding='latin1')
            print("Arquivo CSV lido com sucesso(separador virgula).")
        except:
            print("Arquivo CSV não encontrado.")
            exit()

    # Exibir as primeiras linhas do DataFrame
    print(f"\n Informações do DataFrame:")
    print(f" Número de linhas: {len(df)}")
    print(f" Número de colunas: {len(df.columns)}")

    #filtros
    if 'SG_UF' in df.columns:
        df_pb = df[df['SG_UF'] == 'PB']
        print(f"Paraíba: {len(df_pb), } escolas".replace(',', '.'))
    else:
        print("Coluna 'SG_UF' não encontrada no DataFrame.")
        exit()

    #criar lista
    instituicoes = []

    for _, linha in df_pb.iterrows():
        total = 0
        for campo in ['QT_MAT_BAS', 'QT_MAT_INF', 'QT_MAT_FUND', 'QT_MAT_MED', 'QT_MAT_EJA', 'QT_MAT_PROF', 'QT_MAT_ESP']:
            if campo in df.columns:
                valor = linha.get(campo, 0)
                if pd.isna(valor):
                    valor = 0
                total += int(valor)

        instituicao = {
            "no_entidade": linha.get('NO_ENTIDADE', ''),
            "co_entidade": linha.get('CO_ENTIDADE', ''),
            "no_uf": linha.get('NO_UF', ''),
            "sg_uf": linha.get('SG_UF', ''),
            "co_uf": linha.get('CO_UF', ''),
            "no_municipio": linha.get('NO_MUNICIPIO', ''),
            "co_municipio": linha.get('CO_MUNICIPIO', ''),
            "no_mesorregiao": linha.get('NO_MESORREGIAO', ''),
            "co_mesorregiao": linha.get('CO_MESORREGIAO', ''),
            "no_microrregiao": linha.get('NO_MICRORREGIAO', ''),
            "co_microrregiao": linha.get('CO_MICRORREGIAO', ''),
            "nu_ano_censo": 2024,
            "no_regiao": "Nordeste",
            "co_regiao": 25,
            "qt_mat_bas": linha.get('QT_MAT_BAS', 0),
            "qt_mat_inf": linha.get('QT_MAT_INF', 0),
            "qt_mat_fund": linha.get('QT_MAT_FUND', 0),
            "qt_mat_med": linha.get('QT_MAT_MED', 0),
            "qt_mat_eja": linha.get('QT_MAT_EJA', 0),
            "qt_mat_prof": linha.get('QT_MAT_PROF', 0),
            "qt_mat_esp": linha.get('QT_MAT_ESP', 0),
            "qt_mat_total": int(total)
        }
        instituicoes.append(instituicao)

        #ordenar por matricula
    instituicoes = sorted(instituicoes, key=lambda x: x['qt_mat_total'], reverse=True)

    #salvar em json
    with open('instituicoes_pb_2024.json', 'w', encoding='utf-8') as f:
        json.dump(instituicoes, f, ensure_ascii=False, indent=4)

    #salvar top 3
    top_3 = instituicoes[:3]
    with open('top_3_instituicoes_pb_2024.json', 'w', encoding='utf-8') as f:
        json.dump(top_3, f, ensure_ascii=False, indent=2)

    print("\nProcessamento concluído. Arquivos JSON gerados.")

if __name__ == "__main__":
    main()
