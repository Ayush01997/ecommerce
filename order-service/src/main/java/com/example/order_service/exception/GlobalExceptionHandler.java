package com.example.order_service.exception;

import java.time.Instant;
import java.util.Map;
import java.util.NoSuchElementException;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

import com.example.order_service.client.IncidentPublisher;
import org.slf4j.MDC;

@RestControllerAdvice
public class GlobalExceptionHandler {
	
	private static final Logger log =
            LoggerFactory.getLogger(GlobalExceptionHandler.class);
	
	private final IncidentPublisher incidentPublisher;
	
	public GlobalExceptionHandler(IncidentPublisher incidentPublisher) {
	    this.incidentPublisher = incidentPublisher;
	}
	
	@ExceptionHandler(NoSuchElementException.class)
	public ResponseEntity<Map<String, Object>> handleOrderNotFound(NoSuchElementException ex){
		log.warn("Order lookup failed: {}", ex.getMessage());
		
		
		 incidentPublisher.publish(
		            "ORDER_NOT_FOUND",
		            ex.getMessage(),
		            MDC.get("correlationId")
		    );
		
		 return buildResponse(
	                HttpStatus.NOT_FOUND,
	                "ORDER_NOT_FOUND",
	                ex.getMessage()
	        );
	}
	
    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<Map<String, Object>> handleInvalidOrder(
            IllegalArgumentException ex) {

        log.warn("Invalid order request: {}", ex.getMessage());

        return buildResponse(
                HttpStatus.BAD_REQUEST,
                "INVALID_ORDER_ID",
                ex.getMessage()
        );
    }
    
    @ExceptionHandler(Exception.class)
    public ResponseEntity<Map<String, Object>> handleUnexpectedError(
            Exception ex) {

        log.error("Unexpected application error", ex);

        return buildResponse(
                HttpStatus.INTERNAL_SERVER_ERROR,
                "INTERNAL_SERVER_ERROR",
                "An unexpected error occurred"
        );
    }
	
    private ResponseEntity<Map<String, Object>> buildResponse(
            HttpStatus status, String errorCode, String message) {

        Map<String, Object> body = Map.of(
                "errorCode", errorCode,
                "message", message,
                "timestamp", Instant.now().toString()
        );

        return ResponseEntity.status(status).body(body);
    }
	
	
}
