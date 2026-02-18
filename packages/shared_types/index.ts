export interface CountryBase {
    name: string;
    code: string;
    currency: string;
}

export interface MeasurementBase {
    country_code: string;
    description: string;
    date_announced: string; // DateTime string
    impact_score: number;
}

export interface Measurement extends MeasurementBase {
    id?: number;
    created_at?: string;
}
