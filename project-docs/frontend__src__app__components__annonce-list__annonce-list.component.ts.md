# Component: AnnonceListComponent

Generated from `frontend/src/app/components/annonce-list/annonce-list.component.ts`.

## Source

- Path: `frontend/src/app/components/annonce-list/annonce-list.component.ts`

## Angular Component

- `class`: `AnnonceListComponent`
- `selector`: `'app-annonce-list'`
- `standalone`: `true`
- `imports`: `[CommonModule`

## Methods

- `canEditAnnonce(annonce: Annonce): boolean`
- `chooseAnnonce(annonce: Annonce): void`
- `chooseService(service: Service): void`
- `confirmDelete(annonce: Annonce): void`
- `confirmOrder(): void`
- `constructor(public authService: AuthService, private annonceService: AnnonceService, private toastService: ToastService, private freelancerService: FreelancerService, private serviceService: ServiceService)`
- `deleteAnnonce(): void`
- `getAnnonceOrders(annonceId?: number): Service[]`
- `getFreelancerName(freelancerId: number): string`
- `getImageUrl(imagePath: string | undefined): string`
- `goToPage(p: number): void`
- `hasClientOrdered(annonceId?: number): boolean`
- `if(!Number.isNaN(id): && !this.freelancerDetailLoading.has(id))`
- `if(!Number.isNaN(id): && nom)`
- `if(!annonce.idAnnonce)`
- `if(!service.client_id)`
- `if(!this.authService.isClient(): )`
- `if(!this.authService.isFreelancer(): )`
- `if(!this.formTitre.trim(): || !this.formDescription.trim() || !this.formCategorie.trim() || !this.formDelai)`
- `if(!user || !annonce?.idAnnonce)`
- `if(!user)`
- `if(editing && editing.idAnnonce)`
- `if(index >= 0)`
- `if(input.files && input.files[0])`
- `if(modalElement)`
- `if(nom)`
- `if(service.idService == null)`
- `if(this.hasClientOrdered(annonce.idAnnonce): )`
- `if(this.selectedFile)`
- `loadFreelancers(): void`
- `loadServices(): void`
- `markServiceDone(service: Service): void`
- `nextPage(): void`
- `ngOnInit(): void`
- `onClientReportSubmitted(): void`
- `onImageSelected(event: Event): void`
- `openCreateModal(): void`
- `openEditModal(annonce: Annonce): void`
- `openModal(): void`
- `prevPage(): void`
- `removeImage(): void`
- `reportClient(service: Service): void`
