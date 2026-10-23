package com.example.order_service;

import org.springframework.stereotype.Service;

import datadog.trace.api.Trace;

@Service
public class OrderProcessingService {
	
	@Trace(operationName = "order.validate")
	public void validateOrder(Long id) {
		 if (id == null || id <= 0) {
	            throw new IllegalArgumentException("Invalid order ID");
	        }
	}
	
    @Trace(operationName = "order.process")
    public void processOrder() {

        try {
            Thread.sleep(5000);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException(
                "Order processing interrupted", e
            );
        }
    }
}
