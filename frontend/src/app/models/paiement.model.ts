export interface Paiement {
  id: number;
  dateDebut: Date;
  dateFin: Date;
  statut: string;
  typeForfait: string;
  prix: number;
  duree: number;
  datePaiement: Date;
  modePaiement: string;
}
