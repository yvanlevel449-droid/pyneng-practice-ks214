def convert_ranges_to_ip_list(ip_ranges):
    result = []
    
    for item in ip_ranges:
        if '-' in item:
            parts = item.split('-')
            
            if '.' in parts[1]:
                # Формат: 10.1.1.1-10.1.1.10
                start_ip = parts[0]
                end_ip = parts[1]
                
                start_parts = start_ip.split('.')
                end_parts = end_ip.split('.')
                
                # Меняется только последний октет
                start_last = int(start_parts[3])
                end_last = int(end_parts[3])
                
                for i in range(start_last, end_last + 1):
                    new_ip = f"{start_parts[0]}.{start_parts[1]}.{start_parts[2]}.{i}"
                    result.append(new_ip)
            else:
                # Формат: 10.1.1.1-10
                ip_parts = parts[0].split('.')
                start = int(ip_parts[3])
                end = int(parts[1])
                
                for i in range(start, end + 1):
                    new_ip = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}.{i}"
                    result.append(new_ip)
        else:
            # Одиночный IP
            result.append(item)
    
    return result

# Тест
test_list = ['8.8.4.4', '1.1.1.1-3', '172.21.41.128-172.21.41.132']
print(convert_ranges_to_ip_list(test_list))
