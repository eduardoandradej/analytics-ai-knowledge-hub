# Laboratório 01: a mesma análise de analise.py, em R base (sem pacotes).
# Uso: Rscript analise.R   (execute a partir da pasta do laboratório)

taxa_por_100mil <- function(ocorrencias, populacao) {
  # Vetorizada: devolve NA quando falta dado ou a população é zero.
  ifelse(is.na(ocorrencias) | is.na(populacao) | populacao == 0, NA, ocorrencias / populacao * 1e5)
}

variacao_percentual <- function(anterior, atual) {
  if (is.na(anterior) || anterior == 0 || is.na(atual)) return(NA)
  (atual - anterior) / anterior * 100
}

args <- commandArgs(trailingOnly = TRUE)
arquivo <- if (length(args) > 0) args[1] else file.path("dados", "serie_sintetica.csv")
dados <- read.csv(arquivo, stringsAsFactors = FALSE)
dados$taxa <- taxa_por_100mil(dados$ocorrencias, dados$populacao)
dados$ano <- substr(dados$mes, 1, 4)

cat("regiao,meses,ausentes,taxa_media,taxa_dp,variacao_anual_pct\n")
for (regiao in sort(unique(dados$regiao))) {
  d <- dados[dados$regiao == regiao, ]
  media_ano <- tapply(d$ocorrencias, d$ano, mean, na.rm = TRUE)
  anos <- sort(names(media_ano))
  var_pct <- variacao_percentual(media_ano[[anos[1]]], media_ano[[anos[length(anos)]]])
  cat(sprintf("%s,%d,%d,%.2f,%.2f,%.2f\n", regiao, nrow(d), sum(is.na(d$taxa)),
              round(mean(d$taxa, na.rm = TRUE), 2), round(sd(d$taxa, na.rm = TRUE), 2), round(var_pct, 2)))
}
