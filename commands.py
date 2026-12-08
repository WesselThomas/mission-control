import asyncio
import random

async def satellite(sat_id, telemetry_queue, sem):

    while True:
        try:
            async with sem:
                print(f"SAT-{sat_id}: Communication started.")
                if random.random() < 0.05:
                    raise RuntimeError(f"Satellite malfunction!")

                telemetry = await asyncio.wait_for(
                    generate_telemetry(sat_id),
                    timeout=2.0
                )

                await telemetry_queue.put(telemetry)
                print(f"SAT-{sat_id}: Telemetry received")

        except asyncio.TimeoutError:
            print(f"SAT-{sat_id}: TIMEOUT")

        except Exception as e:
            print(f"SAT-{sat_id}: ERROR - {e}")
            await asyncio.sleep(2)
            print(f"SAT-{sat_id}: RECOVERED")


async def generate_telemetry(sat_id):
    await asyncio.sleep(random.uniform(0.1, 4))

    return sat_id, random.randint(35, 42)

async def process_telemetry(telemetry_queue):
    while True:
        telemetry = await telemetry_queue.get()

        print(telemetry)

        telemetry_queue.task_done()

async def main():
    satellite_tasks = []
    queue = asyncio.Queue()
    sem1 = asyncio.Semaphore(3)

    for i in range(10):
        task = asyncio.create_task(satellite(i, queue, sem1))
        satellite_tasks.append(task)

    processor_task = asyncio.create_task(process_telemetry(queue))

    await asyncio.gather(*satellite_tasks, processor_task)

asyncio.run(main())