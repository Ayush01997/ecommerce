package com.example.order_service.service;

import java.util.NoSuchElementException;

import org.springframework.stereotype.Service;

import com.example.order_service.OrderProcessingService;
import com.example.order_service.dto.CreateOrderRequest;
import com.example.order_service.dto.OrderResponse;
import com.example.order_service.entity.OrderEntity;
import com.example.order_service.repository.OrderRepository;

import datadog.trace.api.Trace;


@Service
public class OrderService {
	
	private final OrderRepository orderRepository;
	private final OrderProcessingService processingService;
	
	public OrderService(OrderRepository orderRepository, OrderProcessingService orderProcessingService) {
        this.orderRepository = orderRepository;
		this.processingService = orderProcessingService;
    }
	
	public OrderResponse createOrder(CreateOrderRequest request) {
		
		OrderEntity order = new OrderEntity();
		order.setProductId(request.productId());
		order.setQuantity(request.quantity());
		order.setStatus("CREATED");
		
		OrderEntity savedOrder = orderRepository.save(order);
		
		return mapToResponse(savedOrder);
	}
	
	public OrderResponse getOrder(Long id) {
		
        processingService.validateOrder(id);

        // Simulated slow operation
        processingService.processOrder();

        // Database operation
        OrderEntity order = fetchOrderFromDatabase(id);

        return mapToResponse(order);
	}
	
    @Trace(operationName = "order.database.fetch")
    public OrderEntity fetchOrderFromDatabase(Long id) {

        return orderRepository.findById(id)
                .orElseThrow(() ->
                    new NoSuchElementException(
                        "Order not found: " + id
                    ));
    }
	
	
	private OrderResponse mapToResponse(OrderEntity order) {
		return new OrderResponse(
                order.getId(),
                order.getProductId(),
                order.getQuantity(),
                order.getStatus()
        );
	}
}
