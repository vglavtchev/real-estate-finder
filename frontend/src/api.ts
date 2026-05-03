import axios from 'axios';

const API_BASE = 'http://localhost:8080';

export const api = {
  getSearches: () => axios.get(`${API_BASE}/searches/`),
  createSearch: (data: any) => axios.post(`${API_BASE}/searches/`, data),
  getProperties: () => axios.get(`${API_BASE}/properties/`),
  getTrends: (zip: string) => axios.get(`${API_BASE}/trends/${zip}`),
};
