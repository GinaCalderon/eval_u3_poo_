public class ValidadorRecepcionMp {
    public static final double PESO_MINIMO_PERMITIDO = 0.0;

    /**
     * TODO 1: Implementar validacion defensiva con clausulas de guarda.
     * Reemplace las validaciones silenciosas de la Unidad 1 lanzando:
     * - DatosRecepcionInvalidosException si detalle, producto o balanza son null,
     * si especie o nombre estan vacios, o si peso <= PESO_MINIMO_PERMITIDO.
     * - PesoFueraDeRangoException si el peso es menor que producto.getPesoMinimo()
     * o mayor que producto.getPesoMaximo().
     */
    public void validar(RecepcionDetalle detalle)
            throws DatosRecepcionInvalidosException, PesoFueraDeRangoException {

        // TODO 1: Implemente aqui las clausulas de guarda y excepciones especificas.
        validarObjetos(detalle);
        validarTextos(detalle.getProducto());
        validarPeso(detalle.getPeso(), detalle.getProducto());
    }

    private void validarObjetos(RecepcionDetalle detalle)
            throws DatosRecepcionInvalidosException {
        if (detalle == null) {
            throw new DatosRecepcionInvalidosException("El detalle es obligatorio");
        }
        if (detalle.getProducto() == null) {
            throw new DatosRecepcionInvalidosException("El producto es obligatorio");
        }
        if (detalle.getBalanza() == null) {
            throw new DatosRecepcionInvalidosException("La balanza es obligatoria");
        }
    }

    private void validarTextos(Producto producto)
            throws DatosRecepcionInvalidosException {
        if (estaVacio(producto.getEspecie())) {
            throw new DatosRecepcionInvalidosException("La especie es obligatoria");
        }
        if (estaVacio(producto.getNombre())) {
            throw new DatosRecepcionInvalidosException("El nombre del producto es obligatorio");
        }
    }

    private void validarPeso(double peso, Producto producto)
            throws DatosRecepcionInvalidosException, PesoFueraDeRangoException {
        if (peso <= PESO_MINIMO_PERMITIDO) {
            throw new DatosRecepcionInvalidosException(
                    "El peso debe ser mayor a " + PESO_MINIMO_PERMITIDO);
        }

        if (peso < producto.getPesoMinimo() || peso > producto.getPesoMaximo()) {
            throw new PesoFueraDeRangoException(
                    "Peso " + peso + " fuera del rango ["
                            + producto.getPesoMinimo() + ", " + producto.getPesoMaximo() + "]");
        }
    }

    private boolean estaVacio(String texto) {
        return texto == null || texto.isBlank();
    }
}