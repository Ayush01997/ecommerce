package com.example.order_service;

import org.springframework.stereotype.Service;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import datadog.trace.api.Trace;

@Service
public class OrderProcessingService {
	
	private static final Logger log =
            LoggerFactory.getLogger(OrderProcessingService.class);
	
	@Trace(operationName = "order.validate")
	public void validateOrder(Long id) {
		 if (id == null || id <= 0) {
	            throw new IllegalArgumentException("Invalid order ID");
	        }
	}
	
    @Trace(operationName = "order.process")
    public void processOrder() {
    	log.info("Order processing started");
        try {
            Thread.sleep(5000);
            log.info("Order processing completed");
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            log.error("Order processing interrupted", e);
            throw new IllegalStateException(
                "Order processing interrupted", e
            );
        }
    }
}
