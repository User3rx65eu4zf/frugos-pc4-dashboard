export type HistoricalPoint = { date: string; close: number };
export type PredictionSummary = {
  ultimoCierre: number;
  prediccion: number;
  variacionPct: number;
  tendencia: "alcista" | "bajista" | "estable";
  rmse: number;
  mape: number;
  ventana: number;
  epocas: number;
  batchSize: number;
  fechaUltimoCierre: string;
};
export type ExperimentResult = {
  periodo: string;
  rango: string;
  ventana: number;
  rmse: number;
  mape: number;
  productivo: boolean;
};

export const predictionData: PredictionSummary = {
  ultimoCierre: 25888.8398,
  prediccion: 25150.225,
  variacionPct: -2.853,
  tendencia: "bajista",
  rmse: 620.5126,
  mape: 2.4801,
  ventana: 30,
  epocas: 20,
  batchSize: 32,
  fechaUltimoCierre: "2026-06-12",
};

export const experimentResults: ExperimentResult[] = [
  {
    periodo: "full",
    rango: "1971-02-05 → 2026-06-12",
    ventana: 60,
    rmse: 2667.0443,
    mape: 11.3901,
    productivo: false,
  },
  {
    periodo: "modern",
    rango: "2000-01-03 → 2026-06-12",
    ventana: 60,
    rmse: 2547.605,
    mape: 10.3277,
    productivo: false,
  },
  {
    periodo: "post_crisis",
    rango: "2009-01-02 → 2026-06-12",
    ventana: 60,
    rmse: 760.84,
    mape: 3.2168,
    productivo: false,
  },
  {
    periodo: "post_crisis",
    rango: "2009-01-02 → 2026-06-12",
    ventana: 30,
    rmse: 671.643,
    mape: 2.6282,
    productivo: false,
  },
  {
    periodo: "post_crisis",
    rango: "2009-01-02 → 2026-06-12",
    ventana: 90,
    rmse: 723.7841,
    mape: 3.076,
    productivo: false,
  },
  {
    periodo: "post_crisis (productivo)",
    rango: "2009-01-02 → 2026-06-12",
    ventana: 30,
    rmse: 620.5126,
    mape: 2.4801,
    productivo: true,
  },
];

export const historicalData: HistoricalPoint[] = [
  { date: "2009-12-31", close: 2269.15 },
  { date: "2010-12-31", close: 2652.87 },
  { date: "2011-12-30", close: 2605.15 },
  { date: "2012-12-31", close: 3019.51 },
  { date: "2013-12-31", close: 4176.59 },
  { date: "2014-12-31", close: 4736.05 },
  { date: "2015-12-31", close: 5007.41 },
  { date: "2016-12-30", close: 5383.12 },
  { date: "2017-12-29", close: 6903.39 },
  { date: "2018-12-31", close: 6635.28 },
  { date: "2019-12-31", close: 8972.6 },
  { date: "2020-12-31", close: 12888.28 },
  { date: "2021-12-31", close: 15644.97 },
  { date: "2022-12-30", close: 10466.48 },
  { date: "2023-12-29", close: 15011.35 },
  { date: "2024-12-31", close: 19310.79 },
  { date: "2025-12-31", close: 23241.99 },
  { date: "2026-06-12", close: 25888.84 },
];
