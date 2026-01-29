const validator = new JustValidate('#form');
validator
    .addField('#id_slug', [
        {
            rule: 'required',
        },
        {
            rule: 'customRegexp',
            value: /w/gi,
            errorMessage: 'Пробелы не разрешены. Пример: "how-to"',
        },
        {
            rule: 'minLength',
            value: 10,
            errorMessage: 'Слишком короткий url',
        },
    ])
    .addField('#id_tag', [
        {
            rule: 'required',
        },
    ])
    .addField('#id_title', [
        {
            rule: 'required',
        },
        {
            rule: 'minLength',
            value: 15,
            errorMessage: 'Слишком короткий заголовок',
        },
    ])
    .addField('#id_thumbnail', [
        {
            rule: 'file',
            value: {
                files: {
                extensions: ['jpeg', 'png','jpg', 'gif'],
                maxSize: 150000,
                types: ['image/jpeg', 'image/png'],
                },
            },
            errorMessage: 'Разрешены изображения с расширениями jpeg, png, jpg, gif и размером до 1.5 МБ',
        },
    ])