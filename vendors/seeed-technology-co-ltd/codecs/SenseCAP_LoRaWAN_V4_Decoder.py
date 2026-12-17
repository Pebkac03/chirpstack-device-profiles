def decode_uplink(input_):
    bytes_ = input_["bytes"]
    bytes_string: str = bytes_2_hex_string(bytes_).toLocaleUpperCase()
    decoded = {
        "valid": True,
        "err": 0,
        "payload": "bytes_string",
        "messages": [],
    }
    measurement = message_analyzed(bytes_string)
    decoded["messages"] = measurement
    return {"data": decoded}


def message_analyzed(message_value):
    try:
        frames: list = unpack(message_value)
        measurement_result_array = []
        for i in range(0, len(frames)):
            item = frames[i]
            data_id = item.data_id
            data_value = item.data_value
            measurement_array = deserialize(data_id, data_value)
            measurement_result_array.append(measurement_array)
        return measurement_result_array
    except Exception as e:
        return str(e)


def unpack(message_value):
    frame_array: list = []
    for i in range(0, len(message_value)):
        remain_message: str = message_value
        data_id = remain_message[0:2].capitalize()
        data_value = None
        data_obj = {}
        package_len = None
        match data_id:
            case "01":
                package_len = 94
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "02":
                package_len = 32
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "03":
                package_len = 64
                if len(remain_message) < package_len:
                    return frame_array
            case "04":
                package_len = 20
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "05":
                package_len = 10
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "06":
                package_len = 44
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "07":
                package_len = 84
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "08":
                package_len = 70
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "09":
                package_len = 36
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "0A":
                package_len = 76
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "0B":
                package_len = 62
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case "0C":
                package_len = 2
                if len(remain_message) < package_len:
                    return frame_array
            case "0D":
                package_len = 10
                if len(remain_message) < package_len:
                    return frame_array
                data_value = remain_message[2:package_len]
                message_value = remain_message[:package_len]
                data_obj = {"data_id": data_id, "data_value": data_value}
            case _:
                return frame_array

        assert type(data_value) is str
        if len(data_value) < 2:
            break
        frame_array.append(data_obj)
    return frame_array


def deserialize(data_id, data_value):
    measurement_array: list = []
    event_list: list = []
    collect_time: int = 0
    match data_id:
        case "01":
            measurement_array = get_up_short_info(data_value)
        case "02":
            measurement_array = get_up_short_info(data_value)
        case "03":
            pass
        case "04":
            measurement_array = [
                {
                    "measurement_id": "3940",
                    "type": "Work Mode",
                    "measurement_value": get_working_mode(data_value[0:2]),
                },
                {
                    "measurement_id": "3942",
                    "type": "Heartbeat Interval",
                    "measurement_value": get_one_week_interval(data_value[4:8]),
                },
                {
                    "measurement_id": "3943",
                    "type": "Periodic Interval",
                    "measurement_value": get_one_week_interval(data_value[8:12]),
                },
                {
                    "measurement_id": "3944",
                    "type": "Event Interval",
                    "measurement_value": get_one_week_interval(data_value[12:16]),
                },
                {
                    "measurement_id": "3941",
                    "type": "SOS Mode",
                    "measurement_value": get_working_mode(data_value[16:18]),
                },
            ]
        case "05":
            measurement_array = [
                {
                    "measurement_id": "3000",
                    "type": "Battery",
                    "measurement_value": get_battery(data_value[0:2]),
                },
                {
                    "measurement_id": "3940",
                    "type": "Work Mode",
                    "measurement_value": get_working_mode(data_value[2:4]),
                },
                {
                    "measurement_id": "3941",
                    "type": "SOS Mode",
                    "measurement_value": get_working_mode(data_value[6:8]),
                },
            ]
        case "06":
            measurement_array = [
                {
                    "measurement_id": "4200",
                    "type": "SOS Event",
                    "measurement_value": event_list[6],
                },
                {
                    "measurement_id": "4197",
                    "type": "Longitude",
                    "measurement_value": get_sensor_value(data_value[16:24], 1000000),
                },
                {
                    "measurement_id": "4198",
                    "type": "Latitude",
                    "measurement_value": get_sensor_value(data_value[24:32], 1000000),
                },
                {
                    "measurement_id": "4097",
                    "type": "Air Temperature",
                    "measurement_value": get_sensor_value(data_value[32:36], 10),
                },
                {
                    "measurement_id": "4199",
                    "type": "Light",
                    "measurement_value": get_sensor_value(data_value[36:40]),
                },
                {
                    "measurement_id": "3000",
                    "type": "Battery",
                    "measurement_value": get_battery(data_value[40:42]),
                },
                {"type": "Timestamp", "measurement_value": collect_time},
            ]
        case "07":
            event_list = this.getEventStatus(data_value[0:6])
            collect_time = this.getUTCTimestamp(data_value[8:16])
            measurement_array = [
                {
                    "measurement_id": "4200",
                    "type": "SOS Event",
                    "measurement_value": event_list[6],
                },
                {
                    "measurement_id": "5001",
                    "type": "Wi-Fi Scan",
                    "measurement_value": get_mac_and_rssi_obj(data_value[16:72]),
                },
                {
                    "measurement_id": "4097",
                    "type": "Air Temperature",
                    "measurement_value": get_sensor_value(data_value[72:76], 10),
                },
                {
                    "measurement_id": "4199",
                    "type": "Light",
                    "measurement_value": get_sensor_value(data_value[76:80]),
                },
                {
                    "measurement_id": "3000",
                    "type": "Battery",
                    "measurement_value": get_battery(data_value[80:82]),
                },
                {"type": "Timestamp", "measurement_value": collect_time},
            ]
        case "08":
            event_list = this.getEventStatus(data_value[0:6])
            collect_time = this.getUTCTimestamp(data_value[8:16])
            measurement_array = [
                {
                    "measurement_id": "4200",
                    "type": "SOS Event",
                    "measurement_value": event_list[6],
                },
                {
                    "measurement_id": "5002",
                    "type": "BLE Scan",
                    "measurement_value": get_mac_and_rssi_obj(data_value[16:58]),
                },
                {
                    "measurement_id": "4097",
                    "type": "Air Temperature",
                    "measurement_value": get_sensor_value(data_value[58:62], 10),
                },
                {
                    "measurement_id": "4199",
                    "type": "Light",
                    "measurement_value": get_sensor_value(data_value[62:66]),
                },
                {
                    "measurement_id": "3000",
                    "type": "Battery",
                    "measurement_value": get_battery(data_value[66:68]),
                },
                {"type": "Timestamp", "measurement_value": collect_time},
            ]
        case "09":
            event_list = this.getEventStatus(data_value[0:6])
            collect_time = this.getUTCTimestamp(data_value[8:16])
            measurement_array = [
                {
                    "measurement_id": "4200",
                    "type": "SOS Event",
                    "measurement_value": event_list[6],
                },
                {
                    "measurement_id": "4197",
                    "type": "Longitude",
                    "measurement_value": get_sensor_value(data_value[16:24], 1000000),
                },
                {
                    "measurement_id": "4198",
                    "type": "Latitude",
                    "measurement_value": get_sensor_value(data_value[24:32], 1000000),
                },
                {
                    "measurement_id": "3000",
                    "type": "Battery",
                    "measurement_value": get_battery(data_value[32:34]),
                },
                {"type": "Timestamp", "measurement_value": collect_time},
            ]
        case "0A":
            event_list = this.getEventStatus(data_value[0:6])
            collect_time = this.getUTCTimestamp(data_value[8:16])
            measurement_array = [
                {
                    "measurement_id": "4200",
                    "type": "SOS Event",
                    "measurement_value": event_list[6],
                },
                {
                    "measurement_id": "5001",
                    "type": "Wi-Fi Scan",
                    "measurement_value": get_mac_and_rssi_obj(data_value[16:72]),
                },
                {
                    "measurement_id": "3000",
                    "type": "Battery",
                    "measurement_value": get_battery(data_value[72:74]),
                },
                {"type": "Timestamp", "measurement_value": collect_time},
            ]
        case "0B":
            event_list = this.getEventStatus(data_value[0:6])
            collect_time = this.getUTCTimestamp(data_value[8:16])
            measurement_array = [
                {
                    "measurement_id": "4200",
                    "type": "SOS Event",
                    "measurement_value": event_list[6],
                },
                {
                    "measurement_id": "5002",
                    "type": "BLE Scan",
                    "measurement_value": get_mac_and_rssi_obj(data_value[16:58]),
                },
                {
                    "measurement_id": "3000",
                    "type": "Battery",
                    "measurement_value": get_battery(data_value[58:60]),
                },
                {"type": "Timestamp", "measurement_value": collect_time},
            ]
        case "0D":
            error_code = this.getInt(data_value)
            error = ""
            match error_code:
                case 0:
                    error = "THE GNSS SCAN TIME OUT"
                case 1:
                    error = "THE WI-FI SCAN TIME OUT"
                case 2:
                    error = "THE WI-FI+GNSS SCAN TIME OUT"
                case 3:
                    error = "THE GNSS+WI-FI SCAN TIME OUT"
                case 4:
                    error = "THE BEACON SCAN TIME OUT"
                case 5:
                    error = "THE BEACON+WI-FI SCAN TIME OUT"
                case 6:
                    error = "THE BEACON+GNSS SCAN TIME OUT"
                case 7:
                    error = "THE BEACON+WI-FI+GNSS SCAN TIME OUT"
                case 8:
                    error = "FAILED TO OBTAIN THE UTC TIMESTAMP"
            measurement_array.append({error_code, error})
    return measurement_array


def get_up_short_info(message_value):
    return [
        {
            "measurement_id": "3000",
            "type": "Battery",
            "measurement_value": get_battery(message_value[0:2]),
        },
        {
            "measurement_id": "3502",
            "type": "Firmware Version",
            "measurement_value": get_soft_version(message_value[2:6]),
        },
        {
            "measurement_id": "3001",
            "type": "Hardware Version",
            "measurement_value": get_hard_version(message_value[6:10]),
        },
        {
            "measurement_id": "3940",
            "type": "Work Mode",
            "measurement_value": get_working_mode(message_value[10:12]),
        },
        {
            "measurement_id": "3942",
            "type": "Heartbeat Interval",
            "measurement_value": get_one_week_interval(message_value[14:18]),
        },
        {
            "measurement_id": "3943",
            "type": "Periodic Interval",
            "measurement_value": get_one_week_interval(message_value[18:22]),
        },
        {
            "measurement_id": "3944",
            "type": "Event Interval",
            "measurement_value": get_one_week_interval(message_value[22:26]),
        },
        {
            "measurement_id": "3941",
            "type": "SOS Mode",
            "measurement_value": get_SOS_mode(message_value[28:30]),
        },
    ]


def get_battery(battery_str: str):
    return lorawan_v2_data_format(battery_str)


def get_soft_version(soft_version):
    return f"{lorawan_v2_data_format(soft_version[0:2])}.{lorawan_v2_data_format(soft_version[2:4])}"


def get_hard_version(hard_version):
    return f"{lorawan_v2_data_format(hard_version[0:2])}.{lorawan_v2_data_format(hard_version[2:4])}"


def get_one_week_interval(str_):
    return lorawan_v2_data_format(str_) * 60


def get_sensor_value(str_, dig=None):
    if str_ == "8000":
        return None
    else:
        return lorawan_v2_data_format(str_, dig)


def bytes_2_hex_string(arr_bytes):
    str_ = ""
    for i in range(0, len(arr_bytes)):
        tmp: str | None = None
        num = arr_bytes[i]
        if num < 0:
            tmp = hex(255 + num + 1)
        else:
            tmp = hex(num)

        if len(tmp) == 1:
            tmp = "0" + tmp

        str_ += tmp
    return str


def lorawan_v2_data_format(str_, divisor=1):
    str_reverse: str = big_endian_transform(str_)
    str2 = to_binary(str_reverse)
    if str2[0:1] == "1":
        arr = str2.split("")
        reverse_arr = [0 if int(item) == 1 else 1 for item in arr]
        str2 = int("".join([str(x) for x in reverse_arr]), base=2) + 1
        return "-" + str(str2 / divisor)
    return int(str2, base=2) / divisor


def big_endian_transform(data):
    data_array = []
    for i in range(0, len(data), 2):
        data_array.append(data[i : i + 2])
    return data_array


def to_binary(arr):
    def map_func(item):
        data = bin(int(item, base=16))
        data_length = len(data)
        if data_length != 8:
            for i in range(0, 8 - data_length):
                data = "0" + data
        return data

    binary_data = [map_func(x) for x in arr]
    return str(binary_data).replace(",", "")


def get_SOS_mode(str_):
    return lorawan_v2_data_format(str_)


def get_mac_and_rssi_obj(pair):
    pairs: list = []
    if len(pair) % 14 == 0:
        for i in range(0, len(pair), 14):
            mac = get_mac_address(pair[i, i + 12])
            if mac:
                rssi = get_Int8_RSSI(pair[i + 12 : i + 14])
                pairs.append({"mac": mac, "rssi": rssi})
            else:
                continue

    return pairs


def get_mac_address(str_: str):
    if str_.lower() == "ffffffffffff":
        return None
    mac_arr = []
    for i in range(1, len(str_)):
        if i % 2 == 1:
            mac_arr.append(str_[i - 1 : 1 + 1])
    mac = ""
    for i in range(i, len(mac_arr)):
        mac = mac + mac_arr[i]
        if i < len(mac_arr) - 1:
            mac = mac + ":"

    return mac


def get_Int8_RSSI(str_):
    return lorawan_v2_data_format(str_)


def get_int(str_):
    return int(str_)


def get_event_status(str_: str) -> list:
    bit_str: str = get_byte_array(str_)
    event: list = []
    for i in range(len(bit_str), -1, -1):
        if i == 0:
            event[i] = bit_str[0]
        else:
            event[i] = bit_str[i - 1 : i]
    return list(reversed(event))


def get_byte_array(str_):
    bytes_: list = []
    for i in range(0, len(str_), 2):
        bytes_.append(str_[i, i + 2])
    return to_binary(bytes_)


def get_working_mode(working_mode):
    return get_int(working_mode)


def get_UTC_timestamp(str_):
    return int(loraWAN_v2_positive_data_format(str_)) * 1000


def loraWAN_v2_positive_data_format(str_, divisor=1):
    str_reverse = big_endian_transform(str_)
    str2 = to_binary(str_reverse)
    return int(str2, base=2) / divisor
